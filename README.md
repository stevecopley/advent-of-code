# Advent of Code

My [Advent of Code][aoc] solutions, written in [Kotlin][kotlin] and [Python](python).

## 2026 Solutions (Python)

Let's try a bit harder...

<table>
    <tr>
        <td><a href="python/aoc2026/day01.py">01</a></td>
        <td><a href="python/aoc2026/day02.py">02</a></td>
        <td>03</td>
        <td>04</td>
        <td>05</td>
    </tr>
</table>

## 2025 Solutions

None!

## 2024 Solutions (Kotlin)

I didn't make much effort!

<table>
    <tr>
        <td><a href="src/aoc2024/Day01.kt">01</a></td>
        <td><a href="src/aoc2024/Day02.kt">02</a></td>
        <td><a href="src/aoc2024/Day03.kt">03</a></td>
        <td><a href="src/aoc2024/Day04.kt">04</a></td>
        <td>05</td>
    </tr>
</table>

## 2023 Solutions (Kotlin)

(Had to stop as we went on holiday)

<table>
    <tr>
        <td><a href="src/aoc2023/Day01.kt">01</a></td>
        <td><a href="src/aoc2023/Day02.kt">02</a></td>
        <td><a href="src/aoc2023/Day03.kt">03</a></td>
        <td><a href="src/aoc2023/Day04.kt">04</a></td>
        <td><a href="src/aoc2023/Day05.kt">05</a></td>
    </tr>
    <tr>
        <td><a href="src/aoc2023/Day06.kt">06</a></td>
        <td><a href="src/aoc2023/Day07.kt">07</a></td>
        <td><a href="src/aoc2023/Day08.kt">08</a></td>
        <td><a href="src/aoc2023/Day09.kt">09</a></td>
        <td><a href="src/aoc2023/Day10.kt">10</a></td>
    </tr>
    <tr>
        <td><a href="src/aoc2023/Day11.kt">11</a></td>
        <td>12</td>
        <td>13</td>
        <td>14</td>
        <td>15</td>
    </tr>
</table>

## Meri Kirihimete!

```
                     *  .  *
                   . _\/ \/_ .
                    \  \ /  /             .      .
      ..    ..    -==>: X :<==-           _\/  \/_
      '\    /'      / _/ \_ \              _\/\/_
        \\//       '  /\ /\  '         _\_\_\/\/_/_/_
   _.__\\\///__._    *  '  *            / /_/\/\_\ \
    '  ///\\\  '                           _/\/\_
        //\\                               /\  /\
      ./    \.             ._    _.       '      '
      ''    ''             (_)  (_)                  <> \  / <>
                            .\::/.                   \_\/  \/_/
           .:.          _.=._\\//_.=._                  \\//
      ..   \o/   ..      '=' //\\ '='             _<>_\_\<>/_/_<>_
      :o|   |   |o:         '/::\'                 <> / /<>\ \ <>
       ~ '. ' .' ~         (_)  (_)      _    _       _ //\\ _
           >O<             '      '     /_/  \_\     / /\  /\ \
       _ .' . '. _                        \\//       <> /  \ <>
      :o|   |   |o:                   /\_\\><//_/\
      ''   /o\   ''     '.|  |.'      \/ //><\\ \/
           ':'        . ~~\  /~~ .       _//\\_
                      _\_._\/_._/_      \_\  /_/
                       / ' /\ ' \                   \o/
       o              ' __/  \__ '              _o/.:|:.\o_
  o    :    o         ' .'|  |'.                  .\:|:/.
    '.\'/.'                 .                 -=>>::>o<::<<=-
    :->@<-:                 :                   _ '/:|:\' _
    .'/.\'.           '.___/*\___.'              o\':|:'/o
  o    :    o           \* \ / */                   /o\
       o                 >--X--<
                        /*_/ \_*\
                      .'   \*/   '.
                            :
                            '
```

## Project layout

- `src/` contains the existing Kotlin solutions and their inputs. Gradle is configured at the repository root.

  With a JDK installed, run a solution from the repository root:

  ```sh
  bash gradlew run -PmainClass=aoc2024.Day01Kt
  ```

- `python/` is a separate [uv](https://docs.astral.sh/uv/) project.

  To run a Python solution, install uv, then from the repository root:

  ```sh
  cd python
  uv run python aoc2026/day01.py
  ```

### Credits

Kotlin project was initially created using the [Advent of Code Kotlin Template][template] from JetBrains.


[aoc]: https://adventofcode.com

[kotlin]: https://kotlinlang.org

[python]: https://python.org

[template]: https://github.com/kotlin-hands-on/advent-of-code-kotlin-template

