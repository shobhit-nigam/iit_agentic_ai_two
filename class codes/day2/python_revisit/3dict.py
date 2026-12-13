
avengers = {"iron man":"suit", 
            "captain":["shield", "hammer" ], 
            "natasha":"awesome", 
            "thor":"hammer"
            }
x_men = { "x-men" : ["wolverine", "sabretooth", "kestrel"]
}
marvel = {
    "one": x_men, 
    "two" : avengers 
}
print(marvel)
print("-"*15)
print(marvel["two"])
print("-"*15)
print(marvel["two"]["captain"]) 
print("-"*15)
print(marvel["two"]["captain"][1]) 
print("-"*15)
print(marvel["two"]["captain"][1][0]) 
