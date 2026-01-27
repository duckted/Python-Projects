dusa_size = int(input())
final_size = dusa_size
while True:
    yobi_size = int(input())
    if yobi_size >= final_size:
        break
    final_size += yobi_size
print(final_size)