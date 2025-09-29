# 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12
# 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31

days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

m, n = map(int, input().split())

if n not in [1, days[m - 1]]:
  print(f"{str(m).zfill(2)}.{str(n - 1).zfill(2)} {str(m).zfill(2)}.{str(n + 1).zfill(2)}")
elif n == 1:
  print(f"{str(m - 1).zfill(2)}.{str(days[m - 2]).zfill(2)} {str(m).zfill(2)}.{str(n + 1).zfill(2)}")
else:
  print(f"{str(m).zfill(2)}.{str(n - 1).zfill(2)} {str(m + 1).zfill(2)}.{str(1).zfill(2)}")