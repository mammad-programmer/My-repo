menue = {"pizza":230,"sandwich":180,"burger":190}
while True :
  order = (input("what would you like to have? :"))
  price_per_item = menue.get(order)
  if price_per_item is None:
    answer= input("sorry , we don't have it , would you want something else ?(yes,no) :")
    if answer.lower() == "no":
      print("Ok,goodbye!")
      break
    else:
      continue
  nums = int(input("how many do you want?: "))
  price = nums * menue[order]
  print("total cost is %i"%(price))
  break
    