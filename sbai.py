message1 = "\n请输入你的性别"
message1 += "\n（填写“男”或“女”）: "
message2 = input(message1)
a = "\n你是给吧"
b = "\n你是拉吧"
c = "\n你是唐++吧"

a1 = "给"
b1 = "拉"
c1 = "唐++"
if message2 == "男":
    print(a)
elif message2 == "女":
    print(b)
else:
    print(c)

if message2 == "男":
    k = a1
elif message2 == "女":
    k = b1
else:
    k = c1

while True:
    user_input = input("人类: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Goodbye! Have a great day!")
        break
    else:
        print(f"AI:你竟然说'{user_input}'，你是{k}吧!")