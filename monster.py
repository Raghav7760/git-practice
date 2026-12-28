# # def max_monsters(exp, powers, bonuses):
# #     # Pair each monster as (power, bonus) and sort by power ascending
# #     monsters = sorted(zip(powers, bonuses))
# #     print(monsters)
# #     defeated = 0
# #     for power, bonus in monsters:
# #         if exp >= power:
# #             exp += bonus
# #             defeated += 1
# #         else:
# #             break  # Can't beat the weakest remaining monster, so stop
# #     return defeated

# # # Example: exp=100, powers=[101, 100, 304], bonuses=[100, 1, 524] -> Output: 2
# # print(max_monsters(100, [101, 100, 304], [100, 1, 524]))


# #pattern B sort by end time
# def max_activities(activities):
#     # activities = [(start, end), ...]
#     # Sort by finish time: x[1]
#     activities.sort(key=lambda x: x[0])
#     print(activities)
    
#     count = 0
#     last_end = -1
#     for start, end in activities:
#         if start >= last_end:
#             count += 1
#             last_end = end
#     return count

# # Example: Output is 3 -> (1,2), (3,4), (5,7)
# print(max_activities([(1, 2), (3, 10), (0, 6), (5, 7), (8, 9)]))



#adding rope problem: You have ropes of different lengths. Connecting two ropes costs the sum of their lengths. Find the minimum total cost to connect all ropes.
import heapq

def min_rope_cost(ropes):
    heapq.heapify(ropes)  # Turns list into a min-heap in O(N)
    total_cost = 0
    
    while len(ropes) > 1:
        first = heapq.heappop(ropes)   # Smallest
        second = heapq.heappop(ropes)  # Second smallest
        print('elem in rope bfr', ropes)
        combined = first + second
        total_cost += combined
        heapq.heappush(ropes, combined)
        print('elem in rope are',ropes)
        
    return total_cost

# Example: [4, 3, 2, 6] -> 2+3=5, 4+5=9, 6+9=15 -> Total: 29
print(min_rope_cost([4, 3, 2, 6]))
