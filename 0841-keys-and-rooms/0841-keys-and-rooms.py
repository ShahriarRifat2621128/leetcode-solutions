class Solution:
    def canVisitAllRooms(self, rooms):
        seen={0}; st=[0]
        while st:
            for k in rooms[st.pop()]:
                if k not in seen: seen.add(k); st.append(k)
        return len(seen)==len(rooms)