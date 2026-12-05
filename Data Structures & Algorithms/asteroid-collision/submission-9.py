class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack=[]
        for i in asteroids:
            if len(stack)==0:
                stack.append(i)
            else:
                X=stack.pop()
                if X<0:
                    stack.append(X)
                    stack.append(i)
                else:
                    if i>0:
                        stack.append(X)
                        stack.append(i)
                    else:
                        while X<i*-1:
                            if len(stack)==0:
                                stack.append(i)
                                break
                            X=stack.pop()
                            if X<0:
                                stack.append(X)
                                stack.append(i)
                                break
                        else: 
                            if X+i==0:
                                continue
                            stack.append(X)
        return stack

