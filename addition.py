def prob_a_or_b(a,b,all_possible_outcomes):
    #chance of event
    prob_a = len(a)/len(all_possible_outcomes)
    prob_b = len(b)/len(all_possible_outcomes)

    #intersection of event a and b
    inter = a.intersection(b)

    probs_inter = len(inter)/len(all_possible_outcomes)

    return(prob_a + prob_b - probs_inter)

#rolling a dice once and getting an even number or odd number

events = {2,4,6}
greater_than_two = {3,4,5,6}
all_possible_rolls = {1,2,3,4,5,6}

#call function for final result
print('probability of getting an even nummber of a number greater than 2')

print(prob_a_or_b(events, greater_than_two,all_possible_rolls))