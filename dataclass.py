from dataclass import dataclass, field, asdict, astuple

@dataclass
class User:
    sort_index :int = field(init= False, repr= False)
    name :str
    family :str
    age :int = 0
    is_vote :bool =field(init= False, repr= True)

    def __post_init__(self):
        self.sort_index = self.age
        self.is_vote = 18 <= self.age <= 70

