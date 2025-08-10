<h3>Telegram-бот: Случайные пользователи и шутки</h3>
<p>Предоставляет случайные и произвольные данные о пользователях и шутки, с возможностью фильтрации и поиска по дате.</p>
<h3>Как пользоваться</h3>
<ol>
<li>Запустите бота с помощью команды <code>/start</code>.</li>
<li>Наберите <code>/</code> — появится список доступных команд.</li>
<li>Выберите нужную команду, следуя подсказкам бота.</li>
<li>Бот выполнит запрос к соответствующему API и отобразит результат.</li>
</ol>
<hr />
<h2>Пользовательские команды</h2>
<table>
<thead>
<tr>
<th>Команда</th>
<th>Описание</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>/random_user</code></td>
<td>Получить случайного пользователя из <a href="https://randomuser.me">Random User API</a>.</td>
</tr>
<tr>
<td><code>/random_joke</code></td>
<td>Получить случайную шутку из <a href="https://official-joke-api.appspot.com/">Official Joke API</a>.</td>
</tr>
<tr>
<td><code>/custom_user</code></td>
<td>Получить одного или нескольких пользователей по параметрам. Требуется ввести: количество пользователей, пол (<code>male</code> или <code>female</code>), национальность (<code>us</code>, <code>gb</code>, <code>fr</code>, <code>de</code>, <code>ru</code>)</td>
</tr>
<tr>
<td><code>/users_by_date</code></td>
<td>Выбрать дату с помощью календаря и получить пользователей, добавленных в этот день.</td>
</tr>
<tr>
<td><code>/jokes_by_date</code></td>
<td>То же самое, но для шуток.</td>
</tr>
</tbody>
</table>
<hr />
<h2>Стандартные команды</h2>
<table>
<thead>
<tr>
<th>Команда</th>
<th>Описание</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>/start</code></td>
<td>Запускает бота.</td>
</tr>
<tr>
<td><code>/help</code></td>
<td>Показывает это справочное сообщение.</td>
</tr>
</tbody>
</table>
<hr />
<h2>Дополнительно</h2>
<ul>
<li>Все полученные пользователи и шутки сохраняются в базу данных SQLite.</li>
<li>Для удобства реализована <strong>пагинация</strong> при просмотре списка пользователей/шуток.</li>
<li>Поиск по дате выполнен с помощью календаря — выбор осуществляется прямо в интерфейсе Telegram.</li>
</ul>
<hr />
<h2>Для запуска, используется:</h2>
<ul>
<li>Python 3</li>
<li><a href="https://github.com/eternnoir/pyTelegramBotAPI">pyTelegramBotAPI (telebot)</a></li>
<li>SQLite + Peewee ORM</li>
<li>Random User API</li>
<li>Official Joke API</li>
<li>Telegram Inline-кнопки и календарь</li>
</ul>
<hr />
<h2>Примеры взаимодействия</h2>
<p><code>/custom_user</code></p>
<blockquote>
<p>Введите количество пользователей: 2<br />
Введите пол (M / F): F<br />
Введите национальность: us  </p>
</blockquote>
<hr />
<blockquote>
<p>Title - Ms<br />
First Name - Arianna<br />
Last Name - Mendoza<br />
Full Name - Ms Arianna Mendoza<br />
Gender - female<br />
Nationality - US<br />
Date of birth 1965-05-06T16:10:27.937Z<br />
Age - 60  </p>
<p>Street: Cherry St 3917<br />
City - Riverside<br />
State - Georgia<br />
Country - United States<br />
Postcode - 49284  </p>
<p>Email - arianna.mendoza@example.com  </p>
<p>Registered<br />
Date - 2008-11-21T16:00:22.516Z  </p>
<p>Phone - (342) 936-5039<br />
Cell - (507) 231-6553<br />
Latitude: 15.9409<br />
Longitude: -155.1917  </p>
<p>Timezone: +8:00<br />
Description: Beijing, Perth, Singapore, Hong Kong  </p>
<p>Photo - https://randomuser.me/api/portraits/women/25.jpg  </p>
<p>Title - Miss<br />
First Name - June<br />
Last Name - Sanchez<br />
Full Name - Miss June Sanchez<br />
Gender - female<br />
Nationality - US<br />
Date of birth 1968-11-04T21:00:38.458Z<br />
Age - 56  </p>
<p>Street: W Belt Line Rd 4479<br />
City - Utica<br />
State - California<br />
Country - United States<br />
Postcode - 48437  </p>
<p>Email - june.sanchez@example.com  </p>
<p>Registered<br />
Date - 2016-10-19T14:25:31.391Z  </p>
<p>Phone - (717) 211-6262<br />
Cell - (201) 960-0158<br />
Latitude: -23.7963<br />
Longitude: 175.0297  </p>
<p>Timezone: +8:00<br />
Description: Beijing, Perth, Singapore, Hong Kong  </p>
<p>Photo - https://randomuser.me/api/portraits/women/91.jpg    </p>
</blockquote>
<p><code>/random_joke</code></p>
<blockquote>
<p>Why did the golfer bring two pairs of pants?  <br />
In case he got a hole in one.    </p>
</blockquote>