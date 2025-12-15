GPU_PRICE = 250
CPU_PRICE = 0.35
RAM_PRICE = 0.10

budget = float(input())
gpu = int(input())
cpu = int(input())
ram = int(input())

gpu_end_price = GPU_PRICE * gpu
cpu_end_price = (CPU_PRICE * gpu_end_price) * cpu
ram_end_price = (RAM_PRICE * gpu_end_price) * ram

total_end_price = gpu_end_price + cpu_end_price + ram_end_price
if gpu > cpu:
    total_end_price -= total_end_price * 0.15

if total_end_price <= budget:
    print(f"You have {budget-total_end_price:.2f} leva left!")
else:
    print(f"Not enough money! You need {total_end_price - budget:.2f} leva more!")