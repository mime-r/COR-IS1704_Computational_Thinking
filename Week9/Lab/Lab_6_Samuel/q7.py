def get_lineup(info):
    
    consolidated_line_up = []
    if not info:
            return consolidated_line_up
    
    for pair in info:
        first, second = pair
        for person in pair:
            if person in consolidated_line_up:
                if consolidated_line_up.index(first) == len(consolidated_line_up) - 1 or consolidated_line_up[consolidated_line_up.index(first) + 1] == second:
                    continue
                else:
                    consolidated_line_up.insert(consolidated_line_up.index(first) + 1, second)
            else:
                consolidated_line_up.append(person)
    return consolidated_line_up[(idx := consolidated_line_up.index('')) + 1:] + consolidated_line_up[:idx]
        

info = [("Chris", "Darren"), ("Alice", "Bob"), ("Darren", ""), ("Bob", "Chris")]
print(get_lineup(info))

info = [("Mary", "Jason"), ("John", "Alan"), ("Jason", "George"), ("Alan", "Christie"), ("Christie", "Mary"), ("George", "")]
print(get_lineup(info))