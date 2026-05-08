import os
import qrcode
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Violation
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///violations.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'traffic-secret-key'

QR_DIR = os.path.join('static', 'qrcodes')
os.makedirs(QR_DIR, exist_ok=True)

db.init_app(app)

with app.app_context():
    db.create_all()


def generate_qr(violation_id, base_url):
    url = f"{base_url}/status/{violation_id}"
    img = qrcode.make(url)
    path = os.path.join(QR_DIR, f"{violation_id}.png")
    img.save(path)
    return path


@app.route('/')
def index():
    total = Violation.query.count()
    unpaid = Violation.query.filter_by(status='Unpaid').count()
    paid = Violation.query.filter_by(status='Paid').count()
    recent = Violation.query.order_by(Violation.id.desc()).limit(5).all()
    return render_template('index.html', total=total, unpaid=unpaid, paid=paid, recent=recent)


@app.route('/add', methods=['GET', 'POST'])
def add_violation():
    if request.method == 'POST':
        v = Violation(
            vehicle_number=request.form['vehicle_number'].upper().strip(),
            violation_type=request.form['violation_type'],
            location=request.form['location'],
            date=datetime.strptime(request.form['date'], '%Y-%m-%d').date(),
            fine_amount=float(request.form['fine_amount'])
        )
        db.session.add(v)
        db.session.commit()
        # Generate QR after we have the ID
        base_url = request.host_url.rstrip('/')
        generate_qr(v.id, base_url)
        flash('Violation logged successfully.', 'success')
        return redirect(url_for('challan', violation_id=v.id))
    return render_template('add_violation.html', today=datetime.today().strftime('%Y-%m-%d'))


@app.route('/challan/<int:violation_id>')
def challan(violation_id):
    v = Violation.query.get_or_404(violation_id)
    qr_path = f"qrcodes/{violation_id}.png"
    return render_template('challan.html', v=v, qr_path=qr_path)


@app.route('/history')
def history():
    query = Violation.query
    vehicle = request.args.get('vehicle', '').strip().upper()
    status = request.args.get('status', '')
    vtype = request.args.get('vtype', '')
    date_from = request.args.get('date_from', '')
    date_to = request.args.get('date_to', '')

    if vehicle:
        query = query.filter(Violation.vehicle_number.contains(vehicle))
    if status:
        query = query.filter_by(status=status)
    if vtype:
        query = query.filter(Violation.violation_type.contains(vtype))
    if date_from:
        query = query.filter(Violation.date >= datetime.strptime(date_from, '%Y-%m-%d').date())
    if date_to:
        query = query.filter(Violation.date <= datetime.strptime(date_to, '%Y-%m-%d').date())

    violations = query.order_by(Violation.id.desc()).all()
    return render_template('history.html', violations=violations,
                           vehicle=vehicle, status=status, vtype=vtype,
                           date_from=date_from, date_to=date_to)


@app.route('/status/<int:violation_id>')
def status(violation_id):
    v = Violation.query.get_or_404(violation_id)
    return render_template('status.html', v=v)


@app.route('/pay/<int:violation_id>', methods=['POST'])
def pay(violation_id):
    v = Violation.query.get_or_404(violation_id)
    v.status = 'Paid'
    db.session.commit()
    flash('Fine marked as Paid.', 'success')
    return redirect(request.referrer or url_for('history'))


if __name__ == '__main__':
    app.run(debug=True)
