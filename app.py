from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simulated ML model (replace with your actual trained model)
class ChurnPredictor:
    def predict(self, features):
        """
        Simplified churn prediction logic
        In production, load your trained model
        """
        # Extract features
        tenure = features.get('tenure', 0)
        monthly_charges = features.get('monthlyCharges', 0)
        total_charges = features.get('totalCharges', 0)
        contract = features.get('contract', '')
        internet_service = features.get('internetService', '')
        payment_method = features.get('paymentMethod', '')
        tech_support = features.get('techSupport', '')
        online_security = features.get('onlineSecurity', '')
        paperless_billing = features.get('paperlessBilling', '')
        dependents = features.get('dependents', '')
        
        # Calculate churn score
        churn_score = 0
        
        # High-risk factors
        if contract == 'Month-to-month':
            churn_score += 30
        if tenure < 12:
            churn_score += 25
        if payment_method == 'Electronic check':
            churn_score += 15
        if tech_support == 'No':
            churn_score += 10
        if online_security == 'No':
            churn_score += 10
        if monthly_charges > 70:
            churn_score += 10
        
        # Low-risk factors
        if contract == 'Two year':
            churn_score -= 20
        if tenure > 36:
            churn_score -= 20
        if tech_support == 'Yes':
            churn_score -= 10
        if dependents == 'Yes':
            churn_score -= 5
        
        # Normalize to 0-100
        churn_score = max(0, min(100, churn_score + 30))
        
        return {
            'willChurn': churn_score >= 50,
            'probability': int(churn_score)
        }

# Initialize predictor
predictor = ChurnPredictor()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Get prediction
        prediction = predictor.predict(data)
        
        return jsonify(prediction)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    # Run on port 5001 to avoid conflicts with AirPlay Receiver
    # Access at: http://localhost:5001
    # For network access: http://YOUR_IP:5001
    app.run(host='0.0.0.0', port=5001, debug=True)
