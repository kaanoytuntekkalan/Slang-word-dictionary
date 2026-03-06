meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL": "bir şakaya karşılık cevap",
            "SHEESH": "onaylamamak",
            "CREEPY": "korkunç",
            "AGGRO": "agresifleşmek/sinirlenme",
            "BTW": "By the way" ,
            "OMG": "Oh my God"
            }
word = input("Anlamadığınız bir kelime var ise yazın (hepsini büyük harflerle yazın!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Yazdığınız kelime ne yazık ki sözlüğümüzde geçmiyor...")
