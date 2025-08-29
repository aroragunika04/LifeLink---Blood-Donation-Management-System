from flask import Flask, render_template, request, redirect, url_for
from manager import Manager, Donor, Recipient

app = Flask(__name__)
manager = Manager()  # Single global manager instance

@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/donor', methods=['GET', 'POST'])
def donor():
    message = None
    if request.method == 'POST':
        donor_obj = Donor(
            name=request.form['name'],
            mobile=request.form['mobile'],
            blood_group=request.form['blood_group'],
            city=request.form['city'],
            available=True
        )
        manager.add_donor(donor_obj)
        message = "Thank you! You are now a registered donor."
    return render_template('donor.html', message=message)

@app.route('/recipient', methods=['GET', 'POST'])
def recipient():
    results = []
    message = None
    if request.method == 'POST':
        name = request.form['name']
        blood_group = request.form['blood_group']
        city = request.form['city']
        urgency_str = request.form['urgency']

        # Map urgency string to numeric (1=Critical, 2=Moderate, 3=Routine)
        urgency_map = {"Critical": 1, "Moderate": 2, "Routine": 3}
        urgency = urgency_map.get(urgency_str, 3)

        recipient_obj = Recipient(name, blood_group, city, urgency)
        manager.add_recipient(recipient_obj, urgency)
        result = manager.process_next_recipient()
        if result is not None:
            results.append(result)
        else:
            message = "No recipients in queue!"

    return render_template('recipient.html', results=results, message=message)

@app.route('/select_donor', methods=['POST'])
def select_donor():
    donor_name = request.form['donor_name']

    # Find donor and mark as unavailable
    for bg_donors in manager.donors_by_bg.values():
        for donor in bg_donors:
            if donor.name == donor_name:
                donor.available = False
                break

    return redirect(url_for('recipient'))

if __name__ == '__main__':
    app.run(debug=True)
