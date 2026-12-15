def pass_sign(n: str):
    valid_sign = ["+", "-"]
    n_array = ["Z_END"] + list(n) + ["Z_END"]

    for i in range(len(n_array)):
        if n_array[i] in valid_sign:
            if n_array[i+1] == "Z_END":
                return False
            if n_array[i+1] in valid_sign:
                return False
            if n_array[i+1] in "0123456789." and n_array[i-1] in "0123456789":
                return False
    return True


def pass_dot(n: str):
    if n.count(".") == 1:

        n_array = ["Z_END"] + list(n) + ["Z_END"]

        for i in range(len(n_array)):
            if n_array[i] == ".":
                # cas 3.0
                if n_array[i+1] in "0123456789":
                    if n_array[i-1] in "0123456789":
                        return True

                # cas 5.
                if n_array[i+1] == "Z_END":
                    if n_array[i-1] in "0123456789":
                        return True

                # cas -.5
                if n_array[i+1] in "0123456789":
                    if n_array[i-1] in "+-":
                        return True

                # cas .4
                if n_array[i-1] == "Z_END":
                    if n_array[i+1] in "0123456789":
                        return True

                # cas 5.e2
                if n_array[i+1] in "eE" and n_array[i-1] in "0123456789":
                    return True

    else:
        return False


def pass_e(n: str):
    if n.count("e") == 1 and n.count("E") == 0 or n.count("E") == 1 and n.count("e") == 0:
        n_array = list(n) + ["Z_END"]
        valid_sign = ["e", "E"]

        if n_array[0] in valid_sign:
            return False

        for i in range(len(n_array)):
            if n_array[i] in valid_sign:
                if n_array[i+1] == "Z_END":
                    return False

                if n_array[i+1] in "+-":
                    if n_array[i+2] == "Z_END":
                        return False
                    
                if "." in n_array[i+1:]:
                    return False

                if n_array[i-1] in "+-" and n_array[i+1] in "0123456789":
                    return False

                if n_array[i+1] in "+-" and n_array[i-1] in "+-":
                    return False 

                if n_array[i+1] in "0123456789" and any(c in ".+-" for c in n_array[i+1:]):
                    return False

                return True
    else:
        return False


def valid_number(n: str):
    if not n:
        return False

    if not all(c in "0123456789+-.eE" for c in n):
        return False

    if not any(c in "0123456789" for c in n):
        return False

    if ("+" in n or "-" in n) and not pass_sign(n):
        return False

    if "." in n and not pass_dot(n):
        return False

    if ("e" in n or "E" in n) and not pass_e(n):
        return False

    return True



def isNumber(s: str) -> bool:
        return valid_number(s)

