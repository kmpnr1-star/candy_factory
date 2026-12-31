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

print(f"big packs: {big_pack} \n medium packs: {mid_pack} \n small packs: {small_pack} \n singles: {single_candy}")

#part 3 calculating of weight and delivery options
#weights (gram):
b_pack_weight = 800
m_pack_weight = 220
s_pack_weight = 80
single_weight = 18

#1 weight
total_weight_kg = (((big_pack*b_pack_weight)+(mid_pack*m_pack_weight)+(small_pack*s_pack_weight)+(single_candy*single_weight) )// 1000)
total_weight_gram = (((big_pack*b_pack_weight)+(mid_pack*m_pack_weight)+(small_pack*s_pack_weight)+(single_candy*single_weight) )% 1000)
print(f"total weight: {total_weight_kg} KG & {total_weight_gram} gram")

#2 shipping method


