from flask import Flask, render_template, request
import time
import math

app = Flask(__name__)

# ================= HOME =================
@app.route('/')
def home():
    return render_template('index.html', welcome=True)


# ================= DIFFIE HELLMAN =================
@app.route('/diffie', methods=['GET', 'POST'])
def diffie():
    result = None
    welcome = True

    if request.method == 'POST':
        welcome = False
        import time
        time.sleep(2)

        p = int(request.form['p'])
        g = int(request.form['g'])
        a = int(request.form['a'])
        b = int(request.form['b'])

        A = pow(g, a, p)
        B = pow(g, b, p)

        key1 = pow(B, a, p)
        key2 = pow(A, b, p)

        result = {
            "p": p,
            "g": g,
            "a": a,
            "b": b,
            "A": A,
            "B": B,
            "key1": key1,
            "key2": key2
        }

    return render_template('diffie.html', result=result, welcome=welcome)

# ================= RSA =================
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (d * e) % phi == 1:
            return d
    return None


@app.route('/rsa', methods=['GET', 'POST'])
def rsa():
    result = None
    welcome = True

    if request.method == 'POST':
        welcome = False
        import time
        time.sleep(2)

        p = int(request.form['p'])
        q = int(request.form['q'])
        message = int(request.form['message'])

        n = p * q
        phi = (p - 1) * (q - 1)

        # Choose e
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        e = 2
        while e < phi:
            if gcd(e, phi) == 1:
                break
            e += 1

        # Find d
        d = None
        for i in range(1, phi):
            if (i * e) % phi == 1:
                d = i
                break

        cipher = pow(message, e, n)
        decrypted = pow(cipher, d, n)

        result = {
            "p": p,
            "q": q,
            "n": n,
            "phi": phi,
            "e": e,
            "d": d,
            "message": message,
            "cipher": cipher,
            "decrypted": decrypted
        }

    return render_template('rsa.html', result=result, welcome=welcome)

if __name__ == '__main__':
    app.run(debug=True)