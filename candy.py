#part 1: general info

quantity = int(input("how many pieces the customer ordered? "))

if quantity <= 0:
    print("ERROR")
    exit()
elif quantity > 10000 :
    print("the order is too big for auto proccecing, please contact with the custumer servise in phone: 0528189080")
    exit()    

club = input("member of the club?(yes/no)")
express_shipping = input("express shipping?(yes/no) ")

#part 2 packaging

big_pack = quantity//48
remain = quantity%48
mid_pack = remain//12
remain = remain%12
small_pack = remain//4
remain = remain%4
single_candy = remain

#test
#print(f"big packs: {big_pack} \n medium packs: {mid_pack} \n small packs: {small_pack} \n singles: {single_candy}")

if big_pack > 0:
    print(f"big packs: {big_pack}")
if mid_pack > 0:
    print(f"medium packs: {mid_pack}")
if small_pack > 0:
    print(f"small packs: {small_pack}")
if single_candy > 0:
    print(f"single candy: {single_candy}")            
#part 3 calculating of weight and delivery options
#weights (gram):
b_pack_weight = 800
m_pack_weight = 220
s_pack_weight = 80
single_weight = 18

#1 weight
total_weight_kg = (((big_pack*b_pack_weight)+(mid_pack*m_pack_weight)+(small_pack*s_pack_weight)+(single_candy*single_weight) )// 1000)
total_weight_gram = (((big_pack*b_pack_weight)+(mid_pack*m_pack_weight)+(small_pack*s_pack_weight)+(single_candy*single_weight) )% 1000)
total_weight = (((big_pack*b_pack_weight)+(mid_pack*m_pack_weight)+(small_pack*s_pack_weight)+(single_candy*single_weight) ))
print(f"total weight: {total_weight_kg} KG & {total_weight_gram} gram")

#2 shipping method
if total_weight <= 5000:
    shipping_method = "bicycle"
elif total_weight <= 20000 :
    shipping_method = "motorcycle"
else : shipping_method = "van"  

print(shipping_method)

#phase 4
#pricing

big_pack_price = 120
mid_pack_price = 35
small_pack_price = 14
single_candy_price = 4

total_price = (big_pack * big_pack_price) + (mid_pack * mid_pack_price) + (small_pack * small_pack_price) + (single_candy * single_candy_price)
full_price = total_price
#discounts
quantity_discuont=0
club_discuont=0
if big_pack >= 3 :
    total_price = total_price*0.9
    quantity_discuont = "y"
if (club == "yes") and (total_price >= 200) :
     total_price = total_price-15
     club_discuont = "y"

#shipping price

shipping_price = 25
express_shipping_price = 50



if total_price >= 300 :
    shipping_price = 0
if express_shipping == "yes":
    shipping_price = express_shipping_price    
if (shipping_method == "van") and (express_shipping == "yes"):
    shipping_price = 90 
    
#test
#print(f"shipping price:{shipping_price}")

#special notice
        
if (single_candy > 0 ) and (express_shipping == "yes"):
    print("attention: single pralines could break/melt!!!")


#invoice summary

print(f"full price: {full_price}")
if quantity_discuont == "y":
    print("quantity discount applied")
if club_discuont == "y":
    print("club discount applied")

print(f"shipping fee: {shipping_price}")

print(f"total amount: {total_price + shipping_price}")