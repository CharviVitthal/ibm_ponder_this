# write the optimal play here. 
# no way to know the optimal play in advance : write all the plays 
# when a's turn, try everything by A and the branch in which A wins is the optimal one 

import time 

def prime_factorize(n):
    # returns prime factors, excluding the number itself and 1
    factors = []
    for i in range(2, n+1):
        while n % i == 0:
            factors.append(i)
            n //= i
    return factors

def clean_up(list_grids):
    # clean up for printing
    to_remove = []
    for lg in list_grids:
        if(lg==[1,1]):
            to_remove.append(lg)
    
    for tr in to_remove:
        list_grids.remove(tr)
    
    return list_grids


def optimal_play(list_grids, a_turn=True):
    # if A's turn: run all possible cuts by A. nte down results in each possible play. 
    # if A wins in any of those, then the final answer is A. otherwise it's B. 

    if(a_turn):
        starting = 'A'
    else:
        starting = 'B'
    # print('this branch starting status = ', list_grids, ' . STARTING = ', starting)

    if a_turn:
        can_play = 0

        if(len(list_grids)==0):
            return 'B'

        else:
            
            A_result = [0]*len(list_grids)
            for lg_index in range(len(list_grids)):
                lg = list_grids[lg_index]
                if(lg[1] <= 1):
                    # A can't play. skip this branch. 
                    can_play = 0
                    this_result = 'B' # A can't play --> B wins 
                    
                    #A_result.append(this_result)
                    A_result[lg_index] = this_result
                    
                elif(lg[1]%2==0):
                    can_play = 1

                    # split by dividing by 2 
                    list_grids_1 = [item for item in list_grids]
                    list_grids_1.remove(lg) # if item != lg]
                    list_grids_1.append([lg[0], lg[1]//2])
                    list_grids_1.append([lg[0], lg[1]//2])

                    # list_grids.remove(lg)
                    # list_grids.append([lg[0], lg[1]//2])
                    # list_grids.append([lg[0], lg[1]//2])

                    # A has played. Now give it to B. 
                    # clean up: remove 1*1 since they can't contribute at all. 
                    # print('status before cleaning = ', list_grids_1)
                    list_grids_1 = clean_up(list_grids_1)
                    # print('status after cleaning = ', list_grids_1)
                    this_result = optimal_play(list_grids_1, a_turn=False)
                    
                    #A_result.append(this_result)
                    A_result[lg_index] = this_result

                elif(lg[1]%2==1):
                    can_play = 1

                    # factorize. split by the smallest factor first.
                    factors = prime_factorize(lg[1])

                    list_grids_1 = [item for item in list_grids] 
                    list_grids_1.remove(lg) # if item != lg]
                    for temp in range(factors[0]):
                        list_grids_1.append([lg[0],lg[1]//factors[0]])

                    # list_grids.remove(lg)
                    # for temp in range(factors[0]):
                    #     list_grids.append([lg[0],lg[1]//factors[0]])

                    # A has played. Now give it to B. 
                    # clean up: remove 1*1 since they can't contribute at all. 
                    # print('status before cleaning = ', list_grids_1)
                    list_grids_1 = clean_up(list_grids_1)
                    # print('status after cleaning = ', list_grids_1)
                    this_result = optimal_play(list_grids_1, a_turn=False)
                    
                    #A_result.append(this_result)
                    A_result[lg_index] = this_result

            # in the multiple possible plays of A (if any), if A has won in any of these, then A wins overall. 
            # print('A branch end: ', A_result)
            # if(len(list_grids)==0):
            #     A_result = ['B']

            if('A' in A_result):
                # print('this branch result = A')
                return 'A'
            else:
                # print('this branch result = B')
                return 'B'

    else:
        can_play = 0

        if(len(list_grids)==0):
            return 'A'
        
        else:

            B_result = [0]*len(list_grids) #[]
            for lg_index in range(len(list_grids)):
                lg = list_grids[lg_index]
                if(lg[0] <= 1):
                    # B can't play. skip this branch. 
                    can_play = 0
                    this_result = 'A' # B can't play --> A wins 
                    
                    #B_result.append(this_result)
                    B_result[lg_index] = this_result
                    
                elif(lg[0]%2==0):
                    can_play = 1

                    # split by dividing by 2 
                    # list_grids.remove(lg)
                    # list_grids.append([lg[0]//2, lg[1]])
                    # list_grids.append([lg[0]//2, lg[1]])
                    list_grids_1 = [item for item in list_grids]
                    list_grids_1.remove(lg) # if item!=lg] #.remove(lg)
                    list_grids_1.append([lg[0]//2, lg[1]])
                    list_grids_1.append([lg[0]//2, lg[1]])

                    # B has played. Now give it to A. 
                    # clean up: remove 1*1 since they can't contribute at all. 
                    # print('status before cleaning = ', list_grids_1)
                    list_grids_1 = clean_up(list_grids_1)
                    # print('status after cleaning = ', list_grids_1)
                    this_result = optimal_play(list_grids_1, a_turn=True)
                    
                    #B_result.append(this_result)
                    B_result[lg_index] = this_result
                    

                elif(lg[0]%2==1):
                    can_play = 1

                    # factorize. split by the smallest factor first.
                    factors = prime_factorize(lg[0])

                    list_grids_1 = [item for item in list_grids] 
                    list_grids_1.remove(lg) # if item!=lg]
                    for temp in range(factors[0]):
                        list_grids_1.append([lg[0]//factors[0],lg[1]])

                    # list_grids.remove(lg)
                    # for temp in range(factors[0]):
                    #     list_grids.append([lg[0]//factors[0],lg[1]])

                    # B has played. Now give it to A. 
                    # clean up: remove 1*1 since they can't contribute at all. 
                    # print('status before cleaning = ', list_grids_1)
                    list_grids_1 = clean_up(list_grids_1)
                    # print('status after cleaning = ', list_grids_1)
                    this_result = optimal_play(list_grids_1, a_turn=True)
                    
                    #B_result.append(this_result)
                    B_result[lg_index] = this_result

            # in the multiple possible plays of B (if any), if B has won in any of these, then B wins overall. 
            # print('B branch end: ', B_result)
            # if(len(list_grids)==0):
            #     B_result = ['A']

            if('B' in B_result):
                # print('This branch result = B')
                return 'B'
            else:
                # print('this branch result = A')
                return 'A' 



A_starts = [True,False]  #[False] 
for a_s in A_starts:
    list_grids = [[30,2]] #,[1,2],[1,2]]
    print('-----------------------------------')
    print('starting grids = ', list_grids)
    print('A starts? ', a_s)

    st = time.time()
    result = optimal_play(list_grids, a_turn=a_s)
    et = time.time()
    print('Who wins? ', result)
    print('time taken = ', (et-st))


# [[2,8], [2,1], [2,1], [2,1]]
# [[34,15]]#,[2,1]] #[[2,8],[2,1],[2,1],[2,1]] #[[2,2]] #,[2,1]] #,[2,1],[2,1],[2,1],[2,1]]