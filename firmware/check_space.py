import os

filesystem = os.statvfs("/")

block_size = filesystem[0]
total_blocks = filesystem[2]
free_blocks = filesystem[3]

total_space = block_size * total_blocks
free_space = block_size * free_blocks

print("Total filesystem space:", total_space, "bytes")
print("Free filesystem space:", free_space, "bytes")
print("Used filesystem space:", total_space - free_space, "bytes")