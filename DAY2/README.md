# Day 2 - Task 1: Book & Library System

## Maine Kya Kiya?

Is task me maine Python me ek chhota sa Library System banaya hai.

### 1. Book Class Banayi
Maine ek `Book` class banayi jisme 3 cheezein hoti hain:
- `title` - Kitab ka naam (jaise Ramayana)
- `author` - Likhne wala (jaise Valmiki)
- `pages` - Kitne pages hain (jaise 500)

Aur `__str__` method se kitab ko sundar tarike se print karwaya:
`Ramayana by Valmiki, 500 pages`

### 2. Library Class Banayi
Maine ek `Library` class banayi jisme:
- `books` naam ki ek khaali list hai
- `add_book()` - Isse library me nayi kitab add hoti hai aur print hota hai "Added: Ramayana..."
- `show_books()` - Isse library ki saari kitabein dikhti hain

Maine `my_lib = Library()` banaya, fir `book1 = Book("Ramayana", "Valmiki", 500)` banake usko library me add kiya.

### 3. Validation Lagaya (Sabse Important Part)
Maine seekha ki galat data ko andar aane se kaise rokte hain.

`Book` class me ye check lagaya:
```python
if pages <= 0:
    raise ValueError("Number of pages must be greater than zero.")