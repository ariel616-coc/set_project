import random
from itertools import count


class Card:
    def __init__(self, shape, number, color, shading):
        self.color = random.choice(color)
        self.shape = random.choice(shape)
        self.shading = random.choice(shading)
        self.number = random.choice(number)


    def is_pair(self, other):
        count = 0
        if self.shape == other.shape:
            count += 1
        if self.color == other.color:
            count += 1
        if self.number == other.number:
            count += 1
        if self.shading == other.shading:
            count += 1

        if count >= 2:
            return True
        else:
            return False



    def __eq__(self, other):
        if not isinstance(other, Card):
            return NotImplemented

        return (
                self.shape == other.shape
                and self.color == other.color
                and self.number == other.number
                and self.shading == other.shading
        )

    def __repr__(self):
        return (
            f"Card(shape='{self.shape}', "
            f"color='{self.color}', "
            f"number={self.number}, "
            f"shading='{self.shading}')"
        )


def create_deck(colors, shapes, numbers, shadings):
    card_list = []
    while len(card_list) < random.randint(10, 82):
        card = Card(shapes, numbers, colors, shadings)
        flag = True
        for cards in card_list:
            if not cards.__eq__(card):
                flag = False
                break
        if flag:
            card_list.append(card)

    return card_list


def good_game_or_not(card_list):
    count = 1
    for card in card_list:
        for cards in card_list:
            if card.is_pair(cards):
                card_list.remove(card)
                card_list.remove(cards)
                count += 1
    if count >= 4:
        return "very good"
    elif count >= 2:
        return  "good"
    else:
        return "bad"


def main():
    shape_list = ['diamond', 'squiggle', 'oval']
    number_list = [1, 2, 3]
    color_list = ['green', 'purple', 'red']
    shading_list = ['solid', 'striped', 'open']
    deck = create_deck(color_list, shape_list, number_list, shading_list)
    good_game_or_not(deck)
    





if __name__ == '__main__':
    main()
