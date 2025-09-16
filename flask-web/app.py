from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 홈 페이지 라우트
@app.route('/')
def home():
    return render_template('home.html', title='홈')

# 구구단 페이지 라우트
@app.route('/gugu', methods=['GET', 'POST'])
def gugu():
    gugu_list = None
    number = None
    if request.method == 'POST':
        try:
            number = int(request.form['number'])
            if 1 <= number <= 9:
                gugu_list = [f"{number} x {i} = {number * i}" for i in range(1, 10)]
            else:
                return "1부터 9까지의 숫자를 입력해주세요.", 400
        except ValueError:
            return "유효한 숫자를 입력해주세요.", 400
    return render_template('gugu.html', title='구구단', gugu_list=gugu_list, number=number)

# 계산기 페이지 라우트
@app.route('/calculator', methods=['GET', 'POST'])
def calculator():
    result = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operator = request.form['operator']

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    return "0으로 나눌 수 없습니다.", 400
                result = num1 / num2
        except (ValueError, KeyError):
            return "유효한 값을 입력해주세요.", 400
    return render_template('calculator.html', title='계산기', result=result)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run(debug=True)