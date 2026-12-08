# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_alembic_4.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: tschwab <tschwab@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 16:38:32 by tschwab           #+#    #+#              #
#    Updated: 2026/12/08 16:43:28 by tschwab          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import alchemy

if __name__ == "__main__":
    print(alchemy.elements.create_air())
    try:
        print(alchemy.elements.create_earth())
    except AttributeError as e:
        print(f"{e.__class__.__name__}: {e}")
