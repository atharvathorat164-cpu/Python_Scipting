import argparse
p=argparse.ArgumentParser()
p.add_argument("a",type=int)
p.add_argument("b",type=str)
args = p.parse_args()
print(args.a+args.b)
