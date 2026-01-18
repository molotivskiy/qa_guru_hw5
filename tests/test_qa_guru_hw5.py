import os
from selene import browser, have

def test_demoqa_e2e():
    browser.open('/automation-practice-form')
    browser.driver.execute_script("$('#fixedban').remove()")
    browser.driver.execute_script("$('footer').remove()")

    browser.element('#firstName').type('Gena')
    browser.element('#lastName').type('Bukin')
    browser.element('#userEmail').type('grandmasterbit@mail.ru')
    browser.all('#genterWrapper label').element_by(have.exact_text('Male')).click()
    browser.element('#userNumber').type('8005553535')
    browser.element('#dateOfBirthInput').click()
    browser.element('[class="react-datepicker__year-select"]').element('[value="1996"]').click()
    browser.element('[class="react-datepicker__month-select"]').element('[value="8"]').click()
    browser.element('[aria-label="Choose Sunday, September 22nd, 1996"]').click()
    browser.element('#subjectsInput').type('en')
    browser.all('.subjects-auto-complete__option').element_by(have.exact_text('English')).click()
    browser.all('#hobbiesWrapper label').element_by(have.exact_text('Music')).click()
    browser.element('#uploadPicture').set_value(os.path.abspath('pon.jpg'))
    browser.element('#currentAddress').type('Moscow, Pushkina street, 1')
    browser.element('#state').click()
    browser.all('[id^=react-select][id*=option]').element_by(have.exact_text('NCR')).click()
    browser.element('#city').click()
    browser.all('[id^=react-select][id*=option]').element_by(have.exact_text('Noida')).click()
    browser.element('#submit').click()

    browser.element('.table-responsive').should(have.text('Gena Bukin'))
    browser.element('.table-responsive').should(have.text('grandmasterbit@mail.ru'))
    browser.element('.table-responsive').should(have.text('Male'))
    browser.element('.table-responsive').should(have.text('8005553535'))
    browser.element('.table-responsive').should(have.text('22 September,1996'))
    browser.element('.table-responsive').should(have.text('English'))
    browser.element('.table-responsive').should(have.text('Music'))
    browser.element('.table-responsive').should(have.text('pon.jpg'))
    browser.element('.table-responsive').should(have.text('Moscow, Pushkina street, 1'))
    browser.element('.table-responsive').should(have.text('NCR Noida'))










