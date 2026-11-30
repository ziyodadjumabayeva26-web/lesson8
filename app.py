# from flask import Flask      

# app=Flask(__name__)     
# @app.route('/')
# def homepage():
#     return 'Bul bizdin homepage'

# @app.route('/start')
# def start():
#     return 'Start url berildi'

# @app.route('/name/<at>')
# def salemlesiw(at):
#     return f'Salem -{at}'

# @app.route('/qosiw/<int:san1>/<int:san2>')
# def qosiw(san1,san2):
#     return f'''<h1>{san1}+{san2}={san1+san2}</h1>'''                                                                     
# @app.route('/random/<int:stop>')
# def randomsan(stop):
#     import random
#     return f'Random saylangan san - {random.randint(1,stop)}'


from flask import Flask


app=Flask(__name__)
@app.route('/aluw/<int:san1>/<int:san2>')
def aluw(san1,san2):
    return f'''{san1}-{san2}={san1-san2}'''


@app.route('/kobeytiruw/<int:san1>/<int:san2>')
def kobeytiruw(san1,san2):
    return f'''{san1}*{san2}={san1*san2}'''


@app.route('/<ati>/<familiyasi>/<jasi>')
def fio(ati,familiyasi,jasi):
    return f'''Ati:{ati} 
<br>
familiyasi:{familiyasi}
<br>
jasi:{jasi}'''





if __name__=='__main__':  
    app.run(debug=True)

