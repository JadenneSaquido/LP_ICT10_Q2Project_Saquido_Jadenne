from pyscript import document

def add_member(e):
    grade8 = {'aria bonsol', 'yijin jeong', 'shimeia sanchez', 'encarna torrejon'}
    grade9 = {'gabrielle ibarra', 'lexi joaquin'}
    grade10 = {'yoninah-dishan lim', 'jadenne saquido', 'jillianne singh'}
    grade11 = {'anthea alavado'}

    first_name = document.getElementById('first_name').value.strip().title()
    last_name = document.getElementById('last_name').value.strip().title()

    is_valid = first_name != '' and last_name != ''

    new_member = {first_name + ' ' + last_name}
    all_members = grade8 | grade9 | grade10 | grade11 | new_member
    total_members = len(all_members)

    members_list = ''
    for name in sorted(all_members):
        members_list += f'<li class="list-group-item">{name}</li>'

    messages = (
        'Please enter both a first name and a last name.',
        f'<h5>All Members</h5><ul class="list-group mb-3">{members_list}</ul>'
        f'<p class="mb-0">Total members: {total_members}</p>'
    )

    document.getElementById('output').innerHTML = messages[is_valid]