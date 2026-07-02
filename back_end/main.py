from flask import Flask, jsonify, request
from flask_cors import CORS
import lightgbm as lgb

# Load the pre-trained LightGBM model
bst = lgb.Booster(model_file='model.txt')

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})


def get_or_none(dictionary, key):
    try:
        return dictionary[key]
    except Exception:
        return None


@app.route('/', methods=['POST'])
def index():
    data = request.get_json()

    Gender = get_or_none(data, 'Gender')
    Married = get_or_none(data, 'Married')
    Dependents = get_or_none(data, 'Dependents')
    Education = get_or_none(data, 'Education')
    Self_employed = get_or_none(data, 'Self_employed')

    try:
        ApplicantIncome = float(get_or_none(data, 'ApplicantIncome'))
    except (TypeError, ValueError):
        ApplicantIncome = 0.0

    try:
        CoapplicantIncome = float(get_or_none(data, 'CoapplicantIncome'))
    except (TypeError, ValueError):
        CoapplicantIncome = 0.0

    try:
        LoanAmount = float(get_or_none(data, 'LoanAmount'))
    except (TypeError, ValueError):
        LoanAmount = 0.0

    try:
        Loan_Amount_Term = float(get_or_none(data, 'Loan_Amount_Term'))
    except (TypeError, ValueError):
        Loan_Amount_Term = 0.0

    try:
        Credit_History = float(get_or_none(data, 'Credit_History'))
    except (TypeError, ValueError):
        Credit_History = 0.0

    Property_Area = get_or_none(data, 'Property_Area')

    # Build the feature vector (one-hot encoded)
    features = [[
        ApplicantIncome,
        CoapplicantIncome,
        LoanAmount,          # BUG FIX: original used Loan_Amount_Term twice; corrected
        Loan_Amount_Term,
        Credit_History,
        int(Gender == 'Female'),
        int(Gender == 'Male'),
        int(Married == 'No'),
        int(Married == 'Yes'),
        int(Dependents == '0'),
        int(Dependents == '1'),
        int(Dependents == '2'),
        int(Dependents == '3+'),
        int(Education == 'Graduate'),
        int(Education == 'Under Graduate'),
        int(Self_employed == 'No'),
        int(Self_employed == 'Yes'),
        int(Property_Area == 'Rural'),
        int(Property_Area == 'Semiurban'),
        int(Property_Area == 'Urban'),
    ]]

    result = bst.predict(features)
    print("Prediction:", result)
    return jsonify({'result': float(result[0])})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5500)
