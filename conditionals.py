anwser_to_great_question = int(input(
    "What is the answer to the  Great Question: ")
    )

if anwser_to_great_question == 42:
    print(
        'Du kennst "The Hitchhikers Guide to the Galaxy", oder?'
        )
elif anwser_to_great_question > 40 and anwser_to_great_question < 44:
    print(
        'Du warst sehr nah'
        )
else:
    print(
        'Schaue dir "The Hitchhikers Guide to the Galaxy" an'
        )