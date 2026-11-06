def read_recycling_data(filename): 
    full_list = []
    index = 0
    with open(filename, "r") as my_file:
        for line in my_file.readlines():
            if index != 0:
                site_name, paper_weight, plastic_weight = line.rstrip("\n").split("%")
                full_list.append((site_name, paper_weight, plastic_weight))
            index += 1
    return full_list


def find_major_collection_sites(filename, minimum_weight): 
    all_data = read_recycling_data(filename)
    sorted_data = []
    leading_material = ""
    total_weight = 0
    for site in all_data:
        site_name, paper_weight, plastic_weight = site
        if int(paper_weight) >= minimum_weight or int(plastic_weight) >= minimum_weight:
            if int(paper_weight) > int(plastic_weight):
                leading_material = "Paper"
            else:
                leading_material = "Plastic"
            total_weight = int(paper_weight) + int(plastic_weight)
            sorted_data.append((site_name, leading_material, total_weight))
                
    return sorted_data
 
 
 
 
 
 
 
 
 
 
# DO NOT CHANGE THE MAIN CODE BELOW: 
filename = "recycling.txt" 
sites = find_major_collection_sites(filename, 40) 
print(sites) 