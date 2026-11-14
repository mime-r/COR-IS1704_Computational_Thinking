def count_emails(file_name, start_time, end_time, sender):
    # Modify the code below.
    counter = 0
    with open(file_name, 'r') as my_file:
        for line in my_file:
            time_stamp, sect_sender, recipient = line.rstrip("\n").split("\t")
            hh, mm, ss_not_formatted = time_stamp.split(":")
            hh, mm, = int(hh), int(mm)
            possible_indicator = ss_not_formatted[-2:]
            if possible_indicator == "AM":
                ss = int(ss_not_formatted[:-2])
                pass
            elif possible_indicator == "PM":
                ss = int(ss_not_formatted[:-2])
                if hh != 12:
                    hh += 12
            else:
                ss = int(ss_not_formatted)
            formatted_time = hh*10000+mm*100+ss
            formatted_start_time = start_time[0]*10000+start_time[1]*100
            formatted_end_time = end_time[0]*10000+end_time[1]*100
            if sect_sender == sender:
                # print(formatted_time, formatted_start_time, formatted_end_time, formatted_start_time <= formatted_time <= formatted_end_time)
                if formatted_start_time <= formatted_time <= formatted_end_time:
                    counter += 1
    return counter

