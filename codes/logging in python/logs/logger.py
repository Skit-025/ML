import logging as lg
lg.basicConfig(
    filename='test_app.log',
    filemode='w+',
    level=lg.DEBUG,
    format='%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    force=True
    )