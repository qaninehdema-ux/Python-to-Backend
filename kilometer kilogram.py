Distance_kilometer=float(input("please enter Distance value in kilometers : "))
weight_kilogram=float(input("please enter weight value in kilogram : "))
Distance_mile=Distance_kilometer*0.621371
Distance_meter=Distance_kilometer*1000
weight_pound=weight_kilogram*2.20462
weight_gram=weight_kilogram*1000
print(f"the Distance meter is {Distance_meter:.2f}\nDistance mile is {Distance_mile:.2f}\nWeight pound is {weight_pound:.2f}\n weight gram is {weight_gram:.2f}")