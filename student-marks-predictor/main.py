# Student Marks Predictor
# Predict marks from study hours using simple linear regression

study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 42, 50, 58, 65, 72, 80, 88]

# Simple prediction: marks = 28 + 7.5 * hours
def predict(hours):
    return 28 + 7.5 * hours

hours = float(input("Enter study hours: "))
print("Predicted marks:", predict(hours))
