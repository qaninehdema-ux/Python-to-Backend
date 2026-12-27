nums=[3,12,-4,18,25,30,14]
found=None
print(type(found))
skipped_neg=0
for item in nums:
    if item<0:
        skipped_neg+=1
        continue
    if item%2==0 and item>15 and  item%3==0:
        found=item
        break
print(f"found is {found} and skipped neg is {skipped_neg}")