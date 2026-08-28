def main(term, statement, constructor):
    constructor += statement
    print(f"On the {term} day of Christmas my true love sent to me{constructor}A partridge in a pear tree\n")
    return constructor

constructor = ""
constructor = main("first", "\n", constructor)
constructor = main("second", "Two turtle doves, and\n", constructor)
constructor = main("third", "Three French hens\n", constructor)
constructor = main("fourth", "Four colly birds\n", constructor)
constructor = main("fifth", "Five gold rings\n", constructor)
constructor = main("seventh", "Seven swans a-swimming\n", constructor)
constructor = main("eighth", "Eight maids a-milking\n", constructor)
constructor = main("ninth", "Nine ladies dancing\n", constructor)
constructor = main("tenth", "Ten lords a-leaping\n", constructor)
constructor = main("eleventh", "Eleven pipers piping\n", constructor)