from flask import Flask,render_template
import random
app = Flask(__name__)
bilgiler=["2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.","Elon Musk ayrıca sosyal ağların düzenlenmesini ve kullanıcıların kişisel verilerinin korunmasını savunmaktadır. Sosyal ağların hakkımızda büyük miktarda bilgi topladığını ve bu bilgilerin daha sonra düşüncelerimizi ve davranışlarımızı manipüle etmek için kullanılabileceğini iddia ediyor.","2019'da yapılan bir araştırmaya göre, insanların %60'ından fazlası akıllı telefonlarındaki iş mesajlarına işten ayrıldıktan sonraki 15 dakika içinde yanıt veriyor."]
@app.route("/")
def hello_world():
    return render_template("index.html")
@app.route("/bilgi")
def bilgi():
   bilgi= random.choice(bilgiler)
   return f'<p>{bilgi}</p> <a href="/">ana sayfa</a>'



app.run(debug=True)