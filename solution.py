def solution(board):
    nb_lignes = len(board)
    nb_colonnes = len(board[0])

    # Chaque cube a 6 faces
    nb_cubes = sum(sum(ligne) for ligne in board)
    faces_totales = 6 * nb_cubes

    contacts = 0
    for i in range(nb_lignes):
        for j in range(nb_colonnes):
            h = board[i][j]
            # Contact sur la hauteur
            contacts += max(0, h - 1)
            # Contact sur la ligne
            if j + 1 < nb_colonnes:
                contacts += min(h, board[i][j + 1])
            # Contact sur la colonne 
            if i + 1 < nb_lignes:
                contacts += min(h, board[i + 1][j])
    return faces_totales - 2 * contacts

print(solution([[1, 2], [0, 1]]))
print(solution([[1]]))
print(solution([[1, 1, 1]]))
print(solution([[1], [1], [1]]))
print(solution([[0, 0], [0, 0]]))
print(solution([[2, 2]]))
print(solution([[4,0,0,1],[0,3,0,0],[0,0,5,0],[0,0,0,9]]))
print(solution([[1,3,4],[2,2,3],[1,2,4]]))
print(solution([[2,2],[2,2]]))
