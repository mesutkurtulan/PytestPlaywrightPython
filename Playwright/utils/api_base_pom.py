from playwright.sync_api import Playwright

loginPayload = {"userEmail":"kenton.kuzey@minuteafter.com","userPassword":"Test123."}
orderPayload = {"orders":[{"country":"Turkey","productOrderedId":"6960eae1c941646b7a8b3ed3"}]}
class APIUtils:

    def login(self, playwright:Playwright, user_credentials):
        userEmail = user_credentials["userEmail"]
        userPassword = user_credentials["userPassword"]
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/auth/login", data={"userEmail":userEmail,"userPassword":userPassword}, headers={"Content-Type": "application/json"})
        assert response.ok
        responseBody = response.json()
        return responseBody["token"]

    def createOrder(self, playwright:Playwright, user_credentials):
        token = self.login(playwright, user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/order/create-order", data=orderPayload, headers={"authorization":token, "Content-Type": "application/json"})
        assert response.ok
        responseBody = response.json()
        return responseBody["orders"][0]


