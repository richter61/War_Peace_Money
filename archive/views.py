from django.shortcuts import render
from .models import Person, Event, Concept, Organization, Material, M_to_Person, M_to_Organization
import networkx as nx
import os
from django.conf import settings
import requests
import urllib.request
import csv

# Create your views here.
#archivevenv\Scripts\activate

#https://archive.org/stream/gospelmessenger148152mill/gospelmessenger148152mill_djvu.txt

def material_list_old(request):
    # 1. Create a graph (use nx.DiGraph() for a directed graph)
    G = nx.Graph()

    #getting the nodes loaded in

    person_list = Person.objects.all()
    if person_list:
        for pers in person_list:
            full_name = str(pers.first_name) + " " + str(pers.middle_name) + " " + str(pers.last_name)
            G.add_node(str(pers.pk), label = full_name, type_of_node = "person")

    event_list = Event.objects.all()
    if event_list:
        for eve in event_list:
            G.add_node(str(eve.pk), label = eve.name, type_of_node = "event")

    concept_list = Concept.objects.all()
    if concept_list:
        for con in concept_list:
            G.add_node(con.pk, label = con.name, type_of_node = "concept")

    organization_list = Organization.objects.all()
    if organization_list:
        for org in organization_list:
            G.add_node(str(org.pk), label = org.name, type_of_node = "organization")

    material_list = Material.objects.all()
    if material_list:
        for mat in material_list:
            G.add_node(str(mat.pk), label = mat.title, type_of_node = "material")

    concept_list = Concept.objects.all()
    if concept_list:
        for con in concept_list:
            G.add_node(str(con.pk), label = con.name, type_of_node = "concept")

    #"REF" : 'Reference',
    #"RES" : 'Responding to',
    #"AUT" : "Author",
    #"REC" : "Recipient"

    m_to_person_list = M_to_Person.objects.all()
    if m_to_person_list:
        for ms in m_to_person_list:
            if ms.relationship_type == "AUT":
                G.add_edge(str(ms.refrence_person.pk), str(ms.base_material.pk), relation = "author")
            elif ms.relationship_type == "RES":
                G.add_edge(str(ms.refrence_person.pk), str(ms.base_material.pk), relation = "in response")
            elif ms.relationship_type == "REC":
                G.add_edge(str(ms.base_material.pk), str(ms.refrence_person.pk), relation = "to")

    m_to_organization_list = M_to_Organization.objects.all()
    if m_to_organization_list:
        for mo in m_to_organization_list:
            if mo.relationship_type == "AUT":
                G.add_edge(str(mo.refrence_organization.pk), str(mo.base_material.pk), relation = "author")
            elif mo.relationship_type == "RES":
                G.add_edge(str(mo.refrence_organization.pk), str(mo.base_material.pk), relation = "in response")
            elif mo.relationship_type == "REC":
                G.add_edge(str(mo.base_material.pk), str(mo.refrence_organization.pk), relation = "to")


    # 2. Add nodes with optional attributes
    #G.add_node("node_1", label="Alice", age=30)
    #G.add_node("node_2", label="Bob", age=25)
    #G.add_node("node_3", label="Charlie", age=35)

    # 3. Add edges with optional weights or attributes
    #G.add_edge("node_1", "node_2", weight=4.5, relation="friend")
    #G.add_edge("node_2", "node_3", weight=1.2, relation="coworker")

    # 4. Write the graph to a GEXF file
    nx.write_gexf(G, r"archive\my_network.gexf")
        
    print("Data is written into the file.")
    return render(request, 'archive/material_list.html', {'graph': "hello"})

def list_maker(f):
    to_render = []

    econ_check = "econom"
    econ_count = 0

    money_check = "money"
    money_count = 0

    dollar_check = "dollar"
    dollar_count = 0

    cost_check = "cost"
    cost_count = 0

    war_check = "war"
    war_count = 0

    war_check2 = "army"
    army_count = 0

    war_check3 = "armament"
    armament_count = 0

    war_false = 'ward'
    war_false2 = 'warm'

    peace_check = "peace"
    peace_count = 0

    military_check = "milita"
    military_count = 0

    capital_check = "capitalis"
    capital_count = 0

    communism_check = 'communis'
    communism_count = 0

    arbitration_check = 'arbitrat'
    arbitration_count = 0
    

    since_last_non_econ = 0
    gap_counter = 0
    econ_count = 0
    line_count = 0

    l_minus_20 = ""
    l_minus_19 = ""
    l_minus_18 = ""
    l_minus_17 = ""
    l_minus_16 = ""
    l_minus_15 = ""
    l_minus_14 = ""
    l_minus_13 = ""
    l_minus_12 = ""
    l_minus_11 = ""
    l_minus_10 = "" 
    l_minus_9 = ""
    l_minus_8 = ""
    l_minus_7 = ""
    l_minus_6 = ""
    l_minus_5 = ""
    l_minus_4 = ""
    l_minus_3 = ""
    l_minus_2 = ""
    l_minus_1 = ""

    with open(f, "r", encoding="utf-8") as response:
        for line in response:
            line_count = line_count + 1
            word_list = line.split()

            for word in word_list:
                since_last_non_econ = since_last_non_econ + 1

                if econ_check.casefold() in word.casefold():
                    econ_count = econ_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    

                    econ_count = econ_count + 1
                    before = l_minus_20 + " " + l_minus_19 + " " + l_minus_18 + " " + l_minus_17 + " " + l_minus_16 + " " + l_minus_15 + " " + l_minus_14 + " " + l_minus_13 + " " + l_minus_12 + " " + l_minus_11 + " " + l_minus_10 + " " + l_minus_9 + " " + l_minus_8 + " " + l_minus_7 + " " + l_minus_6 + " " + l_minus_5 + " " + l_minus_4 + " " + l_minus_3 + " " + l_minus_2 + " " + l_minus_1

                    to_render.append({"line_count": line_count, "word": word, "color": "green", "gap": 1, "num": econ_count, "line": line, "context_before": before, "context_after": "", "last": since_last_non_econ})

                elif money_check.casefold() in word.casefold():
                    money_count = money_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    

                    econ_count = econ_count + 1
                    before = l_minus_20 + " " + l_minus_19 + " " + l_minus_18 + " " + l_minus_17 + " " + l_minus_16 + " " + l_minus_15 + " " + l_minus_14 + " " + l_minus_13 + " " + l_minus_12 + " " + l_minus_11 + " " + l_minus_10 + " " + l_minus_9 + " " + l_minus_8 + " " + l_minus_7 + " " + l_minus_6 + " " + l_minus_5 + " " + l_minus_4 + " " + l_minus_3 + " " + l_minus_2 + " " + l_minus_1

                    to_render.append({"line_count": line_count, "word": word, "color": "green", "gap": 1, "num": econ_count, "line": line, "context_before": before, "context_after": "", "last": since_last_non_econ})

                elif cost_check.casefold() in word.casefold():
                    cost_count = cost_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    

                    econ_count = econ_count + 1
                    before = l_minus_20 + " " + l_minus_19 + " " + l_minus_18 + " " + l_minus_17 + " " + l_minus_16 + " " + l_minus_15 + " " + l_minus_14 + " " + l_minus_13 + " " + l_minus_12 + " " + l_minus_11 + " " + l_minus_10 + " " + l_minus_9 + " " + l_minus_8 + " " + l_minus_7 + " " + l_minus_6 + " " + l_minus_5 + " " + l_minus_4 + " " + l_minus_3 + " " + l_minus_2 + " " + l_minus_1

                    to_render.append({"line_count": line_count, "word": word, "color": "green", "gap": 1, "num": econ_count, "line": line, "context_before": before, "context_after": "", "last": since_last_non_econ})


                elif dollar_check.casefold() in word.casefold():
                    dollar_count = dollar_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    

                    econ_count = econ_count + 1
                    before = l_minus_20 + " " + l_minus_19 + " " + l_minus_18 + " " + l_minus_17 + " " + l_minus_16 + " " + l_minus_15 + " " + l_minus_14 + " " + l_minus_13 + " " + l_minus_12 + " " + l_minus_11 + " " + l_minus_10 + " " + l_minus_9 + " " + l_minus_8 + " " + l_minus_7 + " " + l_minus_6 + " " + l_minus_5 + " " + l_minus_4 + " " + l_minus_3 + " " + l_minus_2 + " " + l_minus_1

                    to_render.append({"line_count": line_count, "word": word, "color": "green", "gap": 1, "num": econ_count, "line": line, "context_before": before, "context_after": "", "last": since_last_non_econ})

                elif capital_check.casefold() in word.casefold():
                    capital_count = capital_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                        gap_counter = 0
                        

                        econ_count = econ_count + 1
                        before = l_minus_20 + " " + l_minus_19 + " " + l_minus_18 + " " + l_minus_17 + " " + l_minus_16 + " " + l_minus_15 + " " + l_minus_14 + " " + l_minus_13 + " " + l_minus_12 + " " + l_minus_11 + " " + l_minus_10 + " " + l_minus_9 + " " + l_minus_8 + " " + l_minus_7 + " " + l_minus_6 + " " + l_minus_5 + " " + l_minus_4 + " " + l_minus_3 + " " + l_minus_2 + " " + l_minus_1

                        to_render.append({"line_count": line_count, "word": word, "color": "green", "gap": 1, "num": econ_count, "line": line, "context_before": before, "context_after": "", "last": since_last_non_econ})

                elif communism_check.casefold() in word.casefold():
                    communism_count = communism_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                        gap_counter = 0
                        

                        econ_count = econ_count + 1
                        before = l_minus_20 + " " + l_minus_19 + " " + l_minus_18 + " " + l_minus_17 + " " + l_minus_16 + " " + l_minus_15 + " " + l_minus_14 + " " + l_minus_13 + " " + l_minus_12 + " " + l_minus_11 + " " + l_minus_10 + " " + l_minus_9 + " " + l_minus_8 + " " + l_minus_7 + " " + l_minus_6 + " " + l_minus_5 + " " + l_minus_4 + " " + l_minus_3 + " " + l_minus_2 + " " + l_minus_1

                        to_render.append({"line_count": line_count, "word": word, "color": "green", "gap": 1, "num": econ_count, "line": line, "context_before": before, "context_after": "", "last": since_last_non_econ})
                
                elif (war_check.casefold() in word.casefold()) and (war_false.casefold() not in word.casefold()) and (war_false2.casefold() not in word.casefold()):
                    war_count = war_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    since_last_non_econ = 0

                    to_render.append({"word": word, "color": "red", "gap": 1, "last": since_last_non_econ})

                elif war_check2.casefold() in word.casefold():
                    army_count = army_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    since_last_non_econ = 0

                    to_render.append({"word": word, "color": "orange", "gap": 1, "last": since_last_non_econ})

                elif war_check3.casefold() in word.casefold():
                    armament_count = armament_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    since_last_non_econ = 0

                    to_render.append({"word": word, "color": "orange", "gap": 1, "last": since_last_non_econ})

                elif military_check.casefold() in word.casefold():
                    military_count = military_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    since_last_non_econ = 0

                    to_render.append({"word": word, "color": "orange", "gap": 1, "last": since_last_non_econ})

                elif peace_check.casefold() in word.casefold():
                    peace_count = peace_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    since_last_non_econ = 0

                    to_render.append({"word": word, "color": "blue", "gap": 1, "last": since_last_non_econ})

                elif arbitration_check.casefold() in word.casefold():
                    arbitration_count = arbitration_count + 1
                    if gap_counter:   
                        to_render.append({"word": word, "color": "white", "gap": gap_counter, "last": since_last_non_econ})
                    gap_counter = 0
                    since_last_non_econ = 0

                    to_render.append({"word": word, "color": "blue", "gap": 1, "last": since_last_non_econ})

                else:
                    gap_counter = gap_counter + 1

            
            l_minus_20 = l_minus_19 
            l_minus_19 = l_minus_18
            l_minus_18 = l_minus_17
            l_minus_17 = l_minus_16
            l_minus_16 = l_minus_15
            l_minus_15 = l_minus_14
            l_minus_14 = l_minus_13
            l_minus_13 = l_minus_12
            l_minus_12 = l_minus_11
            l_minus_11 = l_minus_10
            l_minus_10 = l_minus_9 
            l_minus_9 = l_minus_8
            l_minus_8 = l_minus_7
            l_minus_7 = l_minus_6
            l_minus_6 = l_minus_5
            l_minus_5 = l_minus_4
            l_minus_4 = l_minus_3
            l_minus_3 = l_minus_2
            l_minus_2 = l_minus_1
            l_minus_1 = line

            for j in to_render:
                if ("line_count" in j ) and (j["line_count"] < line_count) and (j["line_count"] > line_count - 20):
                    j["context_after"] = j["context_after"] + " " + line      
            
    return [to_render, econ_count,[econ_count, money_count, dollar_count, cost_count, war_count, army_count, armament_count, peace_count, military_count, capital_count, communism_count, arbitration_count]]

def save_file(url, name):
    file_name = name + ".txt"
    urllib.request.urlretrieve(url, file_name)

def material_list(request):
    #save_file("https://archive.org/stream/gospelmessengerv21quin/gospelmessengerv21quin_djvu.txt", "1883")
    file_url = 'https://archive.org/details/gospelmessenger143153mill/page/n773/mode/2up?'
    to_image = list_maker("1913.txt")
    results = to_image[0]
    numbers = [*range(0, len(to_image[0]))]
    relevant_count = 0
    max_gap = 300

    data = [[max_gap, "", "", "", "", "", "", "", "", "", "", ""],["", "", "", "", "", "", "", "", "", "", "", ""],["econ_count", "money_count", "dollar_count", "cost_count", "war_count", "army_count", "armament_count", "peace_count", "military_count", "capital_count", "communism_count", "arbitration_count"], ["", "", "", "", "", "", "", "", "", "", "", ""],["Count", "Excerpt", "", "", "", "", "", "", "", "", "", ""]]
    data.append(to_image[2])

    for k in numbers:
        if "num" in results[k]:
            if results[k]["last"] < max_gap:
                results[k]["color"] = "darkgreen"
                relevant_count = relevant_count + 1
                results[k]["rel_num"] = relevant_count

                line_to_search = results[k]["line"]
                line_to_search = line_to_search.replace(" ", "+")
                url = '=hyperlink("https://archive.org/details/gospelmessenger143153mill/page/n773/mode/2up?q=%22' + line_to_search + '%22")'

                data.append([relevant_count, results[k]["line"], url, "", "", "", "", "", "", "", "", ""])
                
                print("b:")
                print(relevant_count)

                continue
            else:
                gap_count = 0
                plus_count = 0

                while gap_count < max_gap:
                    plus_count = plus_count + 1
                    try:
                        color_check = results[k+plus_count]["color"] 
                        if (color_check != "green") and (color_check != "white"):
                            results[k]["color"]  = "darkgreen"
                            relevant_count = relevant_count + 1
                            results[k]["rel_num"] = relevant_count

                            print("a:")
                            print(relevant_count)

                            line_to_search = results[k]["line"]
                            line_to_search = line_to_search.replace(" ", "+")
                            url = '=hyperlink("https://archive.org/details/gospelmessenger143153mill/page/n773/mode/2up?q=%22' + line_to_search + '%22")'
                            
                            data.append([relevant_count, results[k]["line"] , url, "", "", "", "", "", "", "", "", ""])
                            
                            break
                        else:
                            gap_count = gap_count + results[k+plus_count]["gap"]
                    except:
                        print("here")
                        break

    numbers2 = [*range(1, relevant_count +1)]

    #with open("1904.csv", mode="w", newline="", encoding="utf-8") as file:
        #writer = csv.writer(file)
        #writer.writerows(data)
    #[econ_count, money_count, dollar_count, cost_count, war_count, army_count, armament_count, peace_count, military_count, capital_count, communism_count, arbitration_count]

    return render(request, 'archive/material_viewer.html', {'info': results, 'econ': numbers2})

