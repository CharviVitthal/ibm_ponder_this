Iterates through all possible moves by each player, and chooses the optimal one. 
Eg: on A's turn, if any of the possible branches return in A winning, then that is the optimal branch and that result (A winning) is considered. 

The following rules/steps are followed: 
1. At any step, before the next person's turn, all 1*1 matrices are removed. 
2. If there are no matrices left for the next person (all the matrices until the previous step were 1*1), he/she looses. 
3. Depending on the edge that is to be cut (m if B's turn & n if A's turn in an m*n matrix), if the edge to be cut is even, then simply divide it in half. And add 2 half sized matrices in it's place. 
4. if the edge to be cut is odd, factorize it and start with the lower factor. Eg: if the edge is 15, factors = 3*5. Cut that edge by a factor of 3 and add 3 smaller (/3) matrices instead. 