# One of the main applications of priority queues is in operating systems—
# for scheduling jobs on a CPU. In this project you are to build a program
# that schedules simulated CPU jobs. Your program should run in a loop,
# each iteration of which corresponds to a time slice for the CPU. Each job
# is assigned a priority, which is an integer between −20 (highest priority)
# and 19 (lowest priority), inclusive. From among all jobs waiting to be processed in a time slice, the CPU must work on a job with highest priority.
# In this simulation, each job will also come with a length value, which is an
# integer between 1 and 100, inclusive, indicating the number of time slices
# that are needed to process this job. For simplicity, you may assume jobs
# cannot be interrupted—once it is scheduled on the CPU, a job runs for a
# number of time slices equal to its length. Your simulator must output the
# name of the job running on the CPU in each time slice and must process
# a sequence of commands, one per time slice, each of which is of the form
# “add job name with length n and priority p” or “no new job this slice”



import heapq
import sys

def run_cpu_simulation():
    priority_queue=[]
    job_counter=0

    current_job=None
    remaining_time=0
    time_slice=1

    print("cpu Simulation")

    while True:
        try:
            command = input(f"slice {time_slice} enter coimmand:").strip()
            if command.lower()=='exit':
                break
        except(IOError,KeyboardInterrupt):
            break

        if command.startswith("add job"):
            try:
                parts= command.split()
                name=parts[2]
                length=int(parts[5])
                priority=int(parts[8])

                heapq.heappush(priority_queue,(priority,job_counter,name,length))
                job_counter+=1
            except (IndexError,ValueError):
                print("invalid command")

        if current_job is None and priority_queue:
            priority,_,name,length=heapq.heappop(priority_queue)
            current_job=name
            remaining_time=length
        if current_job is not None:
            print(f"cpu running : task:{current_job}  (Remaining time:{remaining_time})")
            remaining_time-=1

            if remaining_time<=0:
                print(f"task {current_job} comppleted")
                current_job=None
        else:
            print("cpu is idle")
        time_slice+=1

if __name__ == "__main__":
    run_cpu_simulation()