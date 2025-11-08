import datetime
import re

test_emails = [
    # Корректные адреса
    " user@gmail.com",
    "admin@company.ru",
    "test_123@service.net",
    "Example.User@domain.com",
    "default@study.com",
    " hello@corp.ru  ",
    "user@site.NET",
    "user@domain.coM",
    "user.name@domain.ru",
    "usergmail.com",
    "user@domain",
    "user@domain.org",
    "@mail.ru",
    "name@.com",
    "name@domain.comm",
    "",
    "   ",
]
email_test = {
    "subject": "  Quarterly Report  ",
    "from": "  Alice.Cooper@Company.ru ",
    "to": "   bob_smith@Gmail.com   ",
    "body": "Hello Bob,\n\tHere is the quarterly report.\n\tPlease review and let me know your feedback.\n\nBest,\nAlice",
    "test_data": "Мы \nтренируемся обращаться конкретно \n\tк данному полю и корректировть его \n",
}


def normalize_addresses(email: dict) -> dict:
    """
    Возвращает новый словарь email, в котором адреса отправителя и получателя
    приведены к нижнему регистру и очищены от пробелов по краям.
    """
    email["from"] = email["from"].strip().casefold()
    email["to"] = email["to"].strip().casefold()
    return email


def add_short_body(email: dict) -> dict:
    """
    Возвращает email с новым ключом email["short_body"] —
    первые 10 символов тела письма + "...".
    """
    short_body_text = email["body"][:10]
    email["short_body"] = short_body_text + "..."
    return email


def clean_body_text(body: str) -> str:
    """
    Заменяет табы и переводы строк на пробелы.
    """
    return body.replace("\n", " ").replace("\t", " ")


def build_sent_text(email: dict) -> str:
    """
    Формирует текст письма в формате:

    Кому: {to}, от {from}
    Тема: {subject}, дата {date}
    {clean_body}
    """
    sent_text = f"Кому: {email['to']}, от {email['from']} Тема: {email['subject']} {email["clean_body"]}"
    return sent_text


def check_empty_fields(email: dict) -> tuple[bool, bool]:
    """
    Возвращает кортеж (is_subject_empty, is_body_empty).
    True, если поле пустое.
    """
    is_subject_empty = not email["subject"].strip()
    is_body_empty = not email["body"].strip()
    is_empty_data = (is_subject_empty, is_body_empty)
    return is_empty_data


def extract_login_domain(address: str) -> tuple[str, str]:
    """
    Возвращает логин и домен отправителя.
    Пример: "user@mail.ru" -> ("user", "mail.ru")
    """
    login_sender, domain_sender = address.split("@")
    return login_sender.strip(), domain_sender.strip()


def mask_sender_email(login: str, domain: str) -> str:
    """
    Возвращает маску email: первые 2 символа логина + "***@" + домен.
    """
    masked_from = login[:2] + "***@" + domain
    return masked_from


def get_correct_email(email_list: list[str]) -> list[str]:
    """
    Возвращает список корректных email.
    """
    clean_email_list = []
    for email in email_list:
        clean_email = email.strip().casefold()
        if "@" in clean_email and clean_email.endswith((".com", ".ru", ".net")):
            clean_email_list.append(clean_email)
    return clean_email_list


def get_correct_email_with_regex(email_list: list[str]) -> list[str]:
    # регулярки для проверки email:
    # - имя пользователя: буквы, цифры, точки, плюсы, дефисы (минимум 1 символ, но тут тоже под вопросом)
    # - @ обязательно
    # - Домен: буквы, цифры, дефисы (минимум 1, но тут тоже под вопросом), затем точка, затем буквы/цифры/дефисы/точки (минимум 1, но тут тоже под вопросом)
    # метод добавлен, т.к. в списке recipient могут быть email типа @mail.ru и name@.com, которая подобные проверки не учитывает
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

    valid_emails = []
    for email in email_list:
        if re.match(email_regex, email) and email.endswith((".com", ".ru", ".net")):
            valid_emails.append(email)
    return valid_emails


def create_email(sender: str, recipient: str, subject: str, body: str) -> dict:
    """
    Создает словарь email с базовыми полями:
    'sender', 'recipient', 'subject', 'body'
    """
    email = {
        "sender": sender,  # адрес отправителя
        "recipient": recipient,  # адрес получателя
        "subject": subject,  # тема письма
        "body": body,  # текст письма
    }
    return email


my_email = create_email(
    sender="a.franceva@softmg.ru",
    recipient="recipient@softmg.ru",
    subject="Test email",
    body="This is a test email text to test the create_email method",
)


def add_send_date(email: dict) -> dict:
    """
    Возвращает email с добавленным ключом email["date"] — текущая дата в формате YYYY-MM-DD.
    """
    send_date = datetime.datetime.now()
    email["date"] = send_date.strftime("%Y-%m-%d")
    return email


def sender_email(
        recipient_list: list[str], subject: str, message: str, *, sender="default@study.com"
):
    # проверяем, что recipient_list не пустой
    global email
    if not recipient_list:
        return []

    # Проверить корректность email отправителя и получателей через get_correct_email() - превращаем sender в список и проверяем
    sender_list = [sender]
    filtered_recipient_list = get_correct_email(recipient_list)
    filtered_sender_list = get_correct_email(sender_list)

    if filtered_recipient_list and filtered_sender_list:
        # Если оба корректны, присваиваем отфильтрованные списки обратно
        recipient_list = filtered_recipient_list
        sender_list = filtered_sender_list
        sender = sender_list[0]  # Обновляем sender на отфильтрованный (как строку)
        print("Список корректен!")
    else:
        # Если любой из списков некорректен (пустой после фильтрации), возвращаем []
        if not filtered_recipient_list:
            print("Список получателей некорректен (пустой после фильтрации)!")
        if not filtered_sender_list:
            print("Sender некорректен!")
        return []

    # Проверить пустоту темы и тела письма через check_empty_fields(). Если одно из них пустое — вернуть пустой список.
    is_subject_empty, is_body_empty = check_empty_fields(
        {"subject": subject, "body": message}
    )
    if is_subject_empty or is_body_empty:
        print("Тело и/или тема - пусты!")
        return []
    else:
        print("Тело и/или тема не пусты")

    # Исключить отправку самому себе: пройти по каждому элементу recipient_list в цикле for, если адрес совпадает с sender, удалить его из списка.
    recipient_list = [
        email for email in recipient_list if email != sender.strip().casefold()
    ]

    # Нормализация. Для Sender - создаем один dict - в котором to - пустое. Нормализуем через normalize_addresses и перезаписываем значение из from в sender
    dummy_email_for_sender = {
        "from": sender,
        "to": "",
    }  # "to" оставляем пустым, так как нормализуем только sender
    normalized_dummy_sender = normalize_addresses(dummy_email_for_sender)
    sender = normalized_dummy_sender["from"]  # Берём нормализованный sender

    # Нормализация. Для recipient_list (не известно сколько их может быть в списке) - будем создавать отдельный временный dict
    normalized_recipients = []
    for (
            recipient
    ) in recipient_list:  # проходимся по списку и создаем для каждого - новый dict
        temporary_email_recipient = {"from": "", "to": recipient}
        normalized_email_recipient = normalize_addresses(
            temporary_email_recipient
        )  # нормализовали через функцию
        normalized_recipients.append(
            normalized_email_recipient["to"]
        )  # добавили нормализованный адрес только из to

    # Нормализация. Для subject и body
    subject = clean_body_text(subject)
    clean_body = clean_body_text(message)

    emails: list[dict] = []
    # Создать письмо для каждого получателя функцией create_email().
    for recipient in normalized_recipients:
        email = create_email(
            sender=sender, recipient=recipient, subject=subject, body=clean_body
        )
        add_send_date(email)
        email["from"] = email.pop("sender")  # 'sender' становится 'from'
        email["to"] = email.pop("recipient")  # 'recipient' становится 'to'
        login, domain = extract_login_domain(sender)
        email["sender"] = mask_sender_email(login, domain)
        add_short_body(email)
        email["clean_body"] = clean_body  # нужно для build_sent_text
        email["sent_text"] = build_sent_text(email)
        emails.append(email)

    return emails


emails_result = sender_email(
    test_emails, "Домашняя работа \n\nурок 6 - языковые конструкции ",
    "\nОсновы Python. \tЯзыковые конструкции \tи функции"
)

for email in emails_result:
    print(email["sent_text"])


def sender_email_with_regex(
        recipient_list: list[str], subject: str, message: str, *, sender="default@study.com"
):
    # проверяем, что recipient_list не пустой
    global email
    if not recipient_list:
        return []

    # Проверить корректность email отправителя и получателей через get_correct_email() - превращаем sender
    # в список и проверяем
    # Здесь используем уже метод с регулярками, чтобы исключить некорректные email. Может быть проверки можно было
    # перенести в метод получения login и domain, но данное решение показалось более подходящим
    sender_list = [sender]
    filtered_recipient_list = get_correct_email_with_regex(recipient_list)
    filtered_sender_list = get_correct_email_with_regex(sender_list)
    if filtered_recipient_list and filtered_sender_list:
        # Если оба корректны, присваиваем отфильтрованные списки обратно
        recipient_list = filtered_recipient_list
        sender_list = filtered_sender_list
        sender = sender_list[0]  # Обновляем sender на отфильтрованный (как строку)
        print("Список корректен!")
    else:
        # Если любой из списков некорректен (пустой после фильтра), возвращаем []
        if not filtered_recipient_list:
            print("Список получателей некорректен (пустой после фильтрации)!")
        if not filtered_sender_list:
            print("Sender некорректен!")
        return []

    # Проверить пустоту темы и тела письма через check_empty_fields(). Если одно из них пустое — вернуть пустой список.
    is_subject_empty, is_body_empty = check_empty_fields(
        {"subject": subject, "body": message}
    )
    if is_subject_empty or is_body_empty:
        print("Тело и/или тема - пусты!")
        return []
    else:
        print("Тело и/или тема не пусты")

    # Исключить отправку самому себе: пройти по каждому элементу recipient_list в цикле for, если адрес совпадает с sender, удалить его из списка.
    recipient_list = [
        email for email in recipient_list if email != sender.strip().casefold()
    ]

    # Нормализация. Для Sender - создаем один dict - в котором to - пустое. Нормализуем через normalize_addresses и перезаписываем значение из from в sender
    dummy_email_for_sender = {
        "from": sender,
        "to": "",
    }  # "to" оставляем пустым, так как нормализуем только sender
    normalized_dummy_sender = normalize_addresses(dummy_email_for_sender)
    sender = normalized_dummy_sender["from"]  # Берём нормализованный sender

    # Нормализация. Для recipient_list (не известно сколько их может быть в списке) - будем создавать отдельный временный dict
    normalized_recipients = []
    for (
            recipient
    ) in recipient_list:  # проходимся по списку и создаем для каждого - новый dict
        temporary_email_recipient = {"from": "", "to": recipient}
        normalized_email_recipient = normalize_addresses(
            temporary_email_recipient
        )  # нормализовали через функцию
        normalized_recipients.append(
            normalized_email_recipient["to"]
        )  # добавили нормализованный адрес только из to

    # Нормализация. Для subject и body
    subject = clean_body_text(subject)
    clean_body = clean_body_text(message)

    emails: list[dict] = []
    # Создать письмо для каждого получателя функцией create_email().
    for recipient in normalized_recipients:
        email = create_email(
            sender=sender, recipient=recipient, subject=subject, body=clean_body
        )
        add_send_date(email)
        email["from"] = email.pop("sender")  # 'sender' становится 'from'
        email["to"] = email.pop("recipient")  # 'recipient' становится 'to'
        login, domain = extract_login_domain(sender)
        email["sender"] = mask_sender_email(login, domain)
        add_short_body(email)
        email["clean_body"] = clean_body  # нужно для build_sent_text
        email["sent_text"] = build_sent_text(email)
        emails.append(email)
    return emails


emails_result_with_regex = sender_email_with_regex(
    test_emails, "Домашняя работа \n\nурок 6 - языковые конструкции ",
    "\nОсновы Python. \tЯзыковые конструкции \tи функции"
)

for email in emails_result_with_regex:
    print(email["sent_text"])
