import matplotlib.pyplot as plt
import matplotlib.patches as patches
import time

##Define  2*2 Environmnet
environment = {
    "Room1" : "Clean",
    "Room2" : "Dirty", ## Starts With Dirt Here
    "Room3" : "Clean",
    "Room4" : "Clean"
}
## Mapping for Grid Position
room_position = {
    "Room1" :(0,1), ## Top-Left
    "Room2":(1,1),##Top-Right
    "Room3":(0,0),## Bottom-left
    "Room4":(1,0)## Bottom-Right 
}
rooms = list(environment.keys())
agent_index = 0

## Reflex Agent Function
def relfex_agent(state):
    if state == "Dirty":
        return "Clean"
    else:
        return "Move"
        
## fuction to Draw Grid
def draw_environment(env, agent_pos, step):
    fig, ax = plt.subplots()
    ax.set_xlim(0,2)
    ax.set_ylim(0,2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"step {step}- agent in {rooms[agent_pos]}")
    
    for room, pos in room_position.items():
        x,y = pos
        color = "red" if env[room] == "Dirty" else "green"
        rect = patches.Rectangle((x,y),1,1, facecolor = color, edgecolor = "black" )
        ax.add_patch(rect)
        ax.text(x+0.5, y+0.5, room, ha="center", va="center", color="white", fontsize=10)
        
        
    ## Draw Agents
    agent_x, agent_y = room_position[rooms[agent_pos]]## Find the Agents
    agent_patch =patches.Circle((agent_x+0.5,agent_y+0.5), 0.1, color="blue")## blue circle
    ax.add_patch(agent_patch)
    
    plt.pause(1)
    plt.close()
    
 
##cRun Simulation

plt.ion()
steps = 8

for step in range(steps):
    current_room = rooms[agent_index]
    state = environment[current_room]
    action = relfex_agent(state)
    
    draw_environment(environment,agent_index, step + 1)
    if action == "Clean": ## If the agents is decide to clean this line updates
        environment[current_room] = "Clean"
    else:
        agent_index = (agent_index+1) % len(rooms)

plt.ioff()
print("Simulation Completed!")