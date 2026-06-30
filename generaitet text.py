from transformers import pipeline
import warnings
#отключаем лишние предупреждения
warnings.filterwarnings("ignore")
print("запускаем нейросеть")
#инициализируем генератор текста с рускоязычной моделью
#первый запуск займет время (500мс)
generator=pipeline("text-generation",model="ai-forever/rugpt3small_based_on_gpt2")
print("Введи начало истории....\n")
print("для выхода напиши 'выход'\n")
while(True):
    #получаем текст от пользователя
    user_input=input("Твое начало: ")
    if user_input.lower()=='выход':
        break
    print("ИИ думает...")
    result=generator(user_input,max_leeght=150,#макс длина текста
                     num_return_sequences=1,#сколько вариантов выдать
                     truncation=True,#обрезаь текст если он слишком длинный
                     do_sample=True,#включить креативность
                     temperature=0.8,#уровень безумия(от0.1 до 1.0+)
                     repetition_penalty=1.2)#штрф за повторение одних и тех же слов
#вывод
generated_text=result[0]['generated_text']
print('результат: \n')
print(generated_text)


