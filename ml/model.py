import pickle
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

class BehaviorModel:
    def __init__(self):
        self.scaler = StandardScaler()
        self.model = IsolationForest(contamination=0.05)

    def train(self, X):
        Xs = self.scaler.fit_transform(X)
        self.model.fit(Xs)

    def score(self, X):
        Xs = self.scaler.transform(X)
        return self.model.decision_function(Xs)[0]

    def save(self, path):
        with open(path, "wb") as f:
            pickle.dump(self, f)

    @staticmethod
    def load(path):
        with open(path, "rb") as f:
            return pickle.load(f)
