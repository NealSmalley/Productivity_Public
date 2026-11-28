
def print_indented_list(cmd_list, template, replace_words):
    for replacing_vals in cmd_list:
        for i,replace_word in enumerate(replace_words):
            template.replace(replace_word, replacing_vals[i])
            print("\t " + template)