import flet as ft


def main(page: ft.Page):

    # Hello World
    hello_world = ft.Text("Hello World", size=50)

    # カウンター表示用のオブジェクト
    counter = ft.Text("0", size=50, data=0)

    # ＋ボタンがクリックされた時に呼び出される関数
    def increment_click(e: ft.ControlEvent):
        counter.data += 1
        counter.value = str(counter.data)
        page.update()

    # ➖ボタンがクリックされた時に呼び出される関数
    def decrement_click(e: ft.ControlEvent):
        counter.data -= 1
        counter.value = str(counter.data)
        page.update()

    # ＋ボタンと－ボタンを描画エリアに追加
    page.floating_action_button = ft.Row(
        controls=[
            ft.FloatingActionButton(
                icon=ft.Icons.ADD,
                key="increment",
                on_click=increment_click
            ),
            ft.FloatingActionButton(
                icon=ft.Icons.REMOVE,
                key="decrement",
                on_click=decrement_click
            )
        ],
        alignment=ft.MainAxisAlignment.END,
        spacing=10,
    )

    # コンテンツを描画エリアに追加
    page.add(
        # 実行環境に表示エリアを合わせるためのオブジェクト
        ft.SafeArea(
            expand=True,
            # パーツをまとめるオブジェクト
            content=ft.Container(
                content=ft.Column(
                    controls=[hello_world, counter],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                alignment=ft.alignment.center,
            ),
        )
    )


if __name__ == "__main__":
    ft.app(target=main)
