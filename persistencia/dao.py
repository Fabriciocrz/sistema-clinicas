import pickle
from abc import ABC, abstractmethod


class DAO(ABC):

    @abstractmethod
    def __init__(self, datasource: str = ''):
        self.__datasource = datasource
        self.__cache = {}
        try:
            self.__load()
        except FileNotFoundError:
            self.__dump()

    def __dump(self) -> None:
        with open(self.__datasource, 'wb') as arquivo:
            pickle.dump(self.__cache, arquivo)

    def __load(self) -> None:
        with open(self.__datasource, 'rb') as arquivo:
            self.__cache = pickle.load(arquivo)

    def add(self, key: object, obj: object) -> None:
        self.__cache[key] = obj
        self.__dump()

    def get(self, key: object) -> object:
        try:
            return self.__cache[key]
        except KeyError:
            pass

    def remove(self, key: object) -> None:
        try:
            self.__cache.pop(key)
            self.__dump()
        except KeyError:
            pass

    def get_all(self) -> list:
        return list(self.__cache.values())
