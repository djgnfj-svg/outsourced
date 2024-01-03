

def fix_news(main_title, main_contents):
    '''
    main_title: str
    main_contents: list
    '''
    title = main_title
    content = ''
    for i, con in enumerate(main_contents):
        content += "#  TOP{}: ".format(i+1) +con[0] + '\n'
        content += con[1] + '\n'
        content += '\n'
    return title, content