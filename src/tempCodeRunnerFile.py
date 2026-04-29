while len(graph[curr])>1:
        print(curr)
        board.fill_cell(curr,YELLOW)
        stack.append(curr)
        graph[curr].pop(0)
        
        curr = graph[curr][0]