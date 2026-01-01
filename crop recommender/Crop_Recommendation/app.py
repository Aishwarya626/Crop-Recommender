from flask import Flask,request,render_template
import numpy as np
import pandas
import sklearn
import pickle
import joblib
import warnings

# Suppress sklearn version warnings
warnings.filterwarnings('ignore', category=UserWarning)

try:
    # Try loading with joblib first (handles version mismatches better)
    model = joblib.load('model.pkl')
    sc = joblib.load('standscaler.pkl')
    mx = joblib.load('minmaxscaler.pkl')
except Exception as e:
    # Fall back to pickle if joblib fails
    print(f"Warning loading with joblib: {e}, falling back to pickle")
    model = pickle.load(open('model.pkl','rb'))
    sc = pickle.load(open('standscaler.pkl','rb'))
    mx = pickle.load(open('minmaxscaler.pkl','rb'))


# Some sklearn versions expect a DecisionTreeClassifier to have the attribute
# `monotonic_cst`. If model was pickled with a version that didn't set this
# attribute, newer sklearn code may access it and raise AttributeError. Patch
# loaded estimators by setting `monotonic_cst = None` where missing.
def _patch_monotonic_attr(obj, _visited=None):
    if _visited is None:
        _visited = set()
    try:
        obj_id = id(obj)
    except Exception:
        return
    if obj_id in _visited:
        return
    _visited.add(obj_id)

    # Handle sklearn ensembles, pipelines, and nested estimators
    try:
        # sklearn ensembles (RandomForest, Bagging, etc.)
        if hasattr(obj, 'estimators_') and obj.estimators_ is not None:
            for est in obj.estimators_:
                _patch_monotonic_attr(est, _visited)

        # sklearn Pipeline
        if hasattr(obj, 'steps') and obj.steps is not None:
            for _, step in obj.steps:
                _patch_monotonic_attr(step, _visited)

        # named_steps (safety)
        if hasattr(obj, 'named_steps') and obj.named_steps is not None:
            for step in obj.named_steps.values():
                _patch_monotonic_attr(step, _visited)

        # base estimator (e.g. in Bagging)
        if hasattr(obj, 'base_estimator_') and obj.base_estimator_ is not None:
            _patch_monotonic_attr(obj.base_estimator_, _visited)

        # Finally, if this object looks like a DecisionTree estimator (has tree_)
        # but lacks monotonic_cst, set it to None to avoid AttributeError.
        if hasattr(obj, 'tree_') and not hasattr(obj, 'monotonic_cst'):
            try:
                setattr(obj, 'monotonic_cst', None)
            except Exception:
                pass
    except Exception:
        # defensive: ignore any unexpected structure
        return


# Patch the loaded model(s)
_patch_monotonic_attr(model)


app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route("/predict",methods=['POST'])
def predict():
    N = request.form['Nitrogen']
    P = request.form['Phosporus']
    K = request.form['Potassium']
    temp = request.form['Temperature']
    humidity = request.form['Humidity']
    ph = request.form['pH']
    rainfall = request.form['Rainfall']

    feature_list = [N, P, K, temp, humidity, ph, rainfall]
    single_pred = np.array(feature_list).reshape(1, -1)

    mx_features = mx.transform(single_pred)
    sc_mx_features = sc.transform(mx_features)
    prediction = model.predict(sc_mx_features)

    crop_dict = {1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton", 5: "Coconut", 6: "Papaya", 7: "Orange",
                 8: "Apple", 9: "Muskmelon", 10: "Watermelon", 11: "Grapes", 12: "Mango", 13: "Banana",
                 14: "Pomegranate", 15: "Lentil", 16: "Blackgram", 17: "Mungbean", 18: "Mothbeans",
                 19: "Pigeonpeas", 20: "Kidneybeans", 21: "Chickpea", 22: "Coffee"}

    if prediction[0] in crop_dict:
        crop = crop_dict[prediction[0]]
        result = "{} is the best crop to be cultivated right there".format(crop)
    else:
        result = "Sorry, we could not determine the best crop to be cultivated with the provided data."
    return render_template('index.html',result = result)


if __name__ == "__main__":
    app.run(debug=True)