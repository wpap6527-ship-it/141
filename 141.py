import matplotlib.pyplot as plt

sn=["ethan","charles","steve","mike","will","josph","melrick"]
sm=[40,50,20,45,50,41,28]


mp=[]
for x in sm:
  res=(x/50)*100
  mp.append(res)
print(mp)

def mark_line_chart():
  plt.plot(sn,sm)
  plt.title("student marks graphs")
  plt.xlabel("students names")
  plt.ylabel("students marks")
  plt.show()

mark_line_chart()


def percentage_bar_chart():
   plt.bar(sn,mp)
   plt.title("student percentage graph")
   plt.xlabel("students names")
   plt.ylabel("students percentage")
   plt.show()



percentage_bar_chart()





