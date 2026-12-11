def adjust_recipe(recipe_kosaji, recipe_servs, cook_servs):
    adjust_kosaji = recipe_kosaji * (cook_servs / recipe_servs)
    return adjust_kosaji

def round_kosaji(adjust_kosaji):
    int_part = int(adjust_kosaji)
    frac_part = adjust_kosaji - int_part
    if frac_part >= 0.5:
        return str(int_part) + '.5'
    else:
        return str(int_part)

recipe_servs = int(input('レシピの分量は何人分ですか？：'))

saji_type = ''
while saji_type not in ['L', 'S']:
    saji_type = input('大さじ（L）か小さじ（S）かを入力してください：')

saji_name = '大さじ' if saji_type == 'L' else '小さじ'
recipe_saji = float(input(f'レシピは{saji_name}何杯ですか？：'))

cook_servs = int(input('何人分作りますか？：'))

recipe_kosaji = recipe_saji * 3 if saji_type == 'L' else recipe_saji
adjust_kosaji = adjust_recipe(recipe_kosaji, recipe_servs, cook_servs)

cook_oosaji, cook_kosaji = divmod(adjust_kosaji, 3)

print(f'{cook_servs}人前では、大さじ{cook_oosaji:.0f}杯と小さじが{round_kosaji(cook_kosaji)}杯です。')