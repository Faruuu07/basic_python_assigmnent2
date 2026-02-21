#Q3 - STRING MANIPULATOR


try:
    # taking input from user
    sentence_input = input("Enter a sentence: ")

    # checking if input is empty
    if sentence_input.strip() == "":
        print("You entered an empty sentence!")
    
    else:
        word_list = sentence_input.split()

        print("\n===== STRING ANALYSIS =====")
        print("Original Sentence:", sentence_input)

      
        print("Total Characters (with spaces):", len(sentence_input))
        print("Total Characters (without spaces):", len(sentence_input.replace(" ", "")))

       
        print("Total Words:", len(word_list))

       
        print("UPPERCASE:", sentence_input.upper())
        print("lowercase:", sentence_input.lower())
        print("Title Case:", sentence_input.title())

       
        print("First Word:", word_list[0])
        print("Last Word:", word_list[-1])

        
        reversed_sentence = sentence_input[::-1]
        print("Reversed Sentence:", reversed_sentence)

except Exception as e:
    print("Something went wrong:", e)