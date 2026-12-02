class FakeNews:
    
    def __init__(self, param1 = None, param2 = None):
        self.__hidden_attr = param1

    def get_param1(self):
        return self.__hidden_attr
    
    def set_param1(self, value):
        self.__hidden_attr = value
    
    @property
    def hidden_attr(self):
        return self.__hidden_attr
    
    @hidden_attr.setter
    def hidden_attr(self, value):
        # do some control
        self.__hidden_attr = value
    
    @classmethod
    def class_method(cls):
        ...
    
    def to_json(self):
        return {"title": self.__title}
    
    def __eq__(self, other):
        return self.__hidden_attr == other.__hidden_attr

if __name__ == '__main__':
    item = FakeNews()
    item = FakeNews('param1')
    item = FakeNews('param2')
    item.get_param1()
    item.hidden_attr
    item.hidden_attr = 'hello'
    item.set_param1('hello')
    item._FakeNews__title = 'title'
    print(item.to_json())
    
    itemv1 = FakeNews('itemv1')
    itemv2 = FakeNews('itemv1')
    print(itemv1 == itemv2)