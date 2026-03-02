#i/sur/bin/env python3
#pip install kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.floatlayout import FloatLayout

Builder.load_file('calculator.kv')

class CompoundInterestCalculatorApp(App):
    def build(self):
        return CompoundInterestCalculator()

class CompoundInterestCalculator(FloatLayout):
    def calculate_interest(self):
        principle = float(self.ids.principle_input.text)
        rate = float(self.ids.rate_input.text) / 100
        time = float(self.ids.time_input.text)
        n = float(self.ids.compound_frequency_input.text)

        #m = n
        #A = P(1+r/m)^(mt)
        amount = principle * (1 + rate / n) ** (n * time)
        interest = amount - principle

        self.ids.amount_label.text = f"future amount: ${amount: .2f}"
        #".2f" rounds to 2 decimal places
        self.ids.interest_label.text = f"interest earneed: ${interest: .2f}"

if __name__ == '__main__':
    CompoundInterestCalculatorApp().run()