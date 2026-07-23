movies = {
    "파묘": [1, 11914798],
    "범죄도시4": [2, 11502779],
    "인사이드아웃2": [3, 8799013],
    "베테랑2": [4, 7525302]
}

print(movies["파묘"][1])

for movie in movies:
    # print(movies[movie][0], movies)
    if movies[movie][0] == 3:
        print(movie)

for movie in movies:
    # rint(movie,movies[movie][1])
    if movies[movie][1] > 10000000:
        print(movie)
