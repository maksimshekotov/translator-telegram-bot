# Задание №3
from translate import Translator
import requests
from collections import defaultdict
import telebot
# Задание №5
qwestions = {'как тебя зовут' : "Меня зовут Кира Йошикаге. Мне 33 года. Мой дом находится в северо-восточной части Морио, в районе поместий. Работаю в офисе сети магазинов Kame Yu и домой возвращаюсь, самое позднее, в восемь вечера. Не курю, выпиваю изредка. Ложусь спать в 11 вечера и убеждаюсь, что получаю ровно восемь часов сна, несмотря ни на что. Перед сном я пью тёплое молоко, а также минут двадцать уделяю разминке, поэтому до утра сплю без особых проблем. Утром я просыпаюсь, не чувствуя ни усталости, ни стресса, словно младенец. На медосмотре мне сказали, что никаких проблем нет. Я пытаюсь донести, что я обычный человек, который хочет жить спокойной жизнью. Я не забиваю себе голову проблемами вроде побед или поражений, и не обзавожусь врагами, из-за которых не мог бы уснуть. Я знаю наверняка: в таком способе взаимодействия с обществом и кроется счастье. Хотя, если бы мне пришлось сражаться, я бы никому не проиграл.",
             "сколько тебе лет" : "Мне 33 года.",
             "какие твои предпочитания в женщинах" : "ихнее руки."}

class TextAnalysis():   
    translator= Translator(to_lang="Ru")
    translation = translator.translate("This is a pen.")
    # Задание №1
    memory = defaultdict(list)
    def __init__(self, text, owner, message):

        # Задание №2
        TextAnalysis.memory[owner].append(self)
        
        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")

        # Задание №6

        self.response = self.get_answer()

        if self.text.lower() in qwestions.keys():
            self.get_answer()
        else:
            self.response = "я не понял вопрос, попробуй задать как тебя зовут, сколько тебе лет, или какие твои предпочитания в женщинах"
        TextAnalysis.memory[owner].append(self)
    def get_answer(self):
        return qwestions.get(self.text.lower())
        print('sa') 
        return res
        
  

    def __translate(self, text, from_lang, to_lang):
        try:
            # Задание №4
            translator= Translator(to_lang="Ru")
            translation = translator.translate(text)
            return translation
        except:
            return "Перевод не удался"
