def det(matrix):#行列式の値を返す関数
    n = len(matrix)

    if n == 1:
        return matrix[0][0]
    
    # 2×2なら直接計算
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    
    # 再帰的に計算
    result = 0
    for col in range(n):
        # 小行列を作る（1行目と col 列を除く）
        submatrix = [row[:col] + row[col+1:] for row in matrix[1:]]
        # 余因子展開
        result += ((-1)**col) * matrix[0][col] * det(submatrix)
    
    return result

coefficients = []  # a1,a2などのの係数
input_error = False  # 入力エラーの有無
gyouretu = []
g_number = []

while(1):
    try:
        order = int(input("n = "))  # 多項式の次数
        break
    except:
        print("\033[31m⚠️整数を入力してください⚠️\033[31m")
        continue

while(1):
    input_error = False
    print("\n特性方程式の以下の値を入力してください")
    for i in range(int(order)+1):
        try:
            coefficients.append(float(input(f"a{order - i}=")))
        except ValueError:
            print("\033[31m⚠️数字を入力してください⚠️\033[0m")
            coefficients = []
            input_error = True
            break
    if not input_error and i == order:
        break

for coef in coefficients:  # 係数の1つ
    if coef <= 0:
        print("->\033[34m 不安定です😨\033[0m")
        exit()

print("\n✅条件１をクリアしました🙆\n")

if(order > 2):
    print("🧮行列式は以下の通りです")

    for k in range(len(coefficients) - 1):
        coefficients[k + 1] = coefficients[k + 1] / coefficients[0]
    coefficients[0] = 1

    for det_index in range(order - 2):  # だんだん小さい正方行列（Δ1は計算しない）
        size = order - 1 - det_index
        gyouretu = []
        print(f"\n\033[33mΔ{size}\033[0m")
        for col in range(size):  #縦に並べる
            row_values = [] #横の要素のための行列
            print("|",end = "")
            for row in range(size):  #横に並べる
                number = 2 * row + 1 - col
                if number < len(coefficients) and number >= 0:
                    print(f"{coefficients[number]:5.2f}", end = "\t")
                    row_values.append(coefficients[number])
                    #endで最後に改行が入るのを防ぐ
                else:
                    print(f"{0:5.2f}", end = "\t")
                    row_values.append(0)
            gyouretu.append(row_values)
            print("|")
        g_siki = det(gyouretu)
        print(f"\n行列式 = {g_siki:5.2f}")
        g_number.append(g_siki)

    if all(value > 0 for value in g_number):
        print("\n✅条件２をクリアしました🙆")
        print("->\033[32m 安定です☺️\033[0m")
    else:
        print("\n->\033[34m 不安定です😨\033[0m")
else:
    print("->\033[32m 安定です☺️\033[0m")
