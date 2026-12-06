import random
from Percy import Percy
from TensorPercy import TensorPercy

class Macey:
    def __init__(self, goeis, pixie, alan):
        self.goeis = goeis
        self.pixie = pixie
        self.alan = alan

    def run(self):
        self._init_models()

        self.alan.initialize_dictionaries(self.models)

        self.pixie.fit(self.models, self.alan.update_terminal)
        self.pixie.test(self.models, self.alan.display_results)

        self.refresh()
        self._init_goeis()

    def _init_models(self) -> list:
        self.percy = Percy(3)  
        self.tensor_percy_sigmoid_sgd = TensorPercy(3, activation="sigmoid", optimizer_name="SGD")
        self.tensor_percy_sigmoid_adam = TensorPercy(3, activation="sigmoid", optimizer_name="adam")

        self.models = [
            self.percy, 
            self.tensor_percy_sigmoid_sgd,  
            self.tensor_percy_sigmoid_adam, 
        ]

    def _init_goeis(self):
        for goey in self.goeis:
            goey.start(self.refresh)

    def refresh(self):
        pick1, pick2 = self.pick_images()
        predictions = {}

        images = (
            self.pixie.assets[pick1], 
            self.pixie.assets[pick2]
            )
        
        labels = (
            self.pixie.classifiers[self.pixie.labels[pick1]], 
            self.pixie.classifiers[self.pixie.labels[pick2]]
            )
        
        input1, input2 = (
            self.pixie.inputs[pick1], 
            self.pixie.inputs[pick2]
            )

        for model in self.models:
            prediction1 = self.pixie.classifiers[model.predict_one(input1)]
            prediction2 = self.pixie.classifiers[model.predict_one(input2)]
        
            predictions[model.name] = (prediction1, prediction2)


        for goey in self.goeis:
            goey.update_widgets(images, predictions, labels)

    def pick_images(self):
        return (random.randrange(len(self.pixie.assets)), random.randrange(len(self.pixie.assets)))