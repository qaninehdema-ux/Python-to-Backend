txs = [200, -50, 0, -300, 150, -80, 500]
balance=100
rejected =0
for tx in txs:
    if tx==0:
        continue
    if tx<0:
        if (balance+tx)<0:
            rejected+=1
            continue
        balance+=tx
        if balance>=500:
            break
print(f"balance is {balance} and rejected is {rejected}")
#