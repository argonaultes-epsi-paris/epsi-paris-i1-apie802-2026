# Entity business model
# Used to save application state
# __ => dunder => double underscore
# contains all newsletters
class Newsletters:
    ...

# contains all news of one newsletter
class Newsletter:
    ...

# only one news    
class News:
    ...
    
# DTO
# Include resources to transfer to client
class DTONewsletter:
    ...
    
class DTONews:
    ...